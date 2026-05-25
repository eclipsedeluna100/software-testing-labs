/**
 * Нагрузочный тест: виртуальные пользователи отправляют GET на endpoint.
 * Параметры нагрузки задаются при запуске: --vus N --duration Ts
 */
import http from 'k6/http';
import { check, sleep } from 'k6';
import { Rate, Trend } from 'k6/metrics';
import { TARGET_URL } from '../config.js';

const errorRate = new Rate('errors');
const responseTime = new Trend('response_time_custom', true);

export const options = {
  vus: Number(__ENV.VUS) || 10,
  duration: __ENV.DURATION || '30s',
  thresholds: {
    http_req_failed: ['rate<0.50'],
    http_req_duration: ['p(95)<15000'],
  },
};

export default function () {
  const res = http.get(TARGET_URL, {
    tags: { name: 'GET_posts' },
    timeout: '10s',
  });

  responseTime.add(res.timings.duration);

  const ok = check(res, {
    'status is 200': (r) => r.status === 200,
    'body contains userId': (r) => {
      try {
        const body = r.json();
        return body && typeof body.userId === 'number';
      } catch {
        return false;
      }
    },
  });

  errorRate.add(!ok);
  sleep(0.3);
}

export function handleSummary(data) {
  const scenario = `${options.vus}vu_${options.duration}`;
  return {
    [`results/summary_${scenario}.json`]: JSON.stringify(data, null, 2),
    stdout: textSummary(data),
  };
}

function textSummary(data) {
  const m = data.metrics;
  const reqs = m.http_reqs?.values?.count ?? 0;
  const failed = m.http_req_failed?.values?.rate ?? 0;
  const avg = m.http_req_duration?.values?.avg ?? 0;
  const p95 = m.http_req_duration?.values?.['p(95)'] ?? 0;

  return [
    '',
    '=== Краткая сводка (ЛР-8) ===',
    `URL: ${TARGET_URL}`,
    `VUs: ${options.vus}, duration: ${options.duration}`,
    `Запросов: ${reqs}`,
    `Ошибки (http_req_failed): ${(failed * 100).toFixed(2)}%`,
    `Время ответа avg: ${avg.toFixed(2)} ms, p95: ${p95.toFixed(2)} ms`,
    '',
  ].join('\n');
}
