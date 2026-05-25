/**
 * Нагрузка на локальную статическую страницу (без внешней сети).
 * Перед запуском: .\scripts\start-static-server.ps1
 */
import http from 'k6/http';
import { check, sleep } from 'k6';

const BASE_URL = __ENV.BASE_URL || 'http://127.0.0.1:8080';

export const options = {
  vus: Number(__ENV.VUS) || 10,
  duration: __ENV.DURATION || '30s',
  thresholds: {
    http_req_failed: ['rate<0.05'],
    http_req_duration: ['p(95)<1000'],
  },
};

export default function () {
  const res = http.get(`${BASE_URL}/index.html`, { timeout: '5s' });
  check(res, {
    'status is 200': (r) => r.status === 200,
    'body has h1': (r) => r.body && r.body.includes('Lab08'),
  });
  sleep(0.1);
}

export function handleSummary(data) {
  const scenario = `static_${options.vus}vu_${options.duration}`;
  const m = data.metrics;
  const reqs = m.http_reqs?.values?.count ?? 0;
  const failed = m.http_req_failed?.values?.rate ?? 0;
  const avg = m.http_req_duration?.values?.avg ?? 0;
  const p95 = m.http_req_duration?.values?.['p(95)'] ?? 0;
  const summary = [
    '',
    '=== Lab 8 summary (local static) ===',
    `URL: ${BASE_URL}/index.html`,
    `VUs: ${options.vus}, duration: ${options.duration}`,
    `Requests: ${reqs}`,
    `http_req_failed: ${(failed * 100).toFixed(2)}%`,
    `http_req_duration avg: ${avg.toFixed(2)} ms, p95: ${p95.toFixed(2)} ms`,
    '',
  ].join('\n');
  return {
    [`results/summary_${scenario}.json`]: JSON.stringify(data, null, 2),
    stdout: summary,
  };
}
