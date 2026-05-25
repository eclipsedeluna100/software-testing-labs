/**
 * Общие настройки для скриптов k6 (ЛР-8).
 * Переопределение через переменные окружения: BASE_URL, ENDPOINT
 */
export const BASE_URL = __ENV.BASE_URL || 'https://jsonplaceholder.typicode.com';
export const ENDPOINT = __ENV.ENDPOINT || '/posts/1';
export const TARGET_URL = `${BASE_URL}${ENDPOINT}`;
