import assert from 'node:assert/strict';
import { once } from 'node:events';
import test from 'node:test';
import app from '../server.js';

test('Express entry point serves health and non-secret configuration status', async (t) => {
  const server = app.listen(0, '127.0.0.1');
  t.after(() => new Promise((resolve) => server.close(resolve)));
  await once(server, 'listening');

  const baseUrl = `http://127.0.0.1:${server.address().port}`;
  const healthResponse = await fetch(`${baseUrl}/api/health`);
  assert.equal(healthResponse.status, 200);
  assert.deepEqual(await healthResponse.json(), { ok: true });

  const configResponse = await fetch(`${baseUrl}/api/config-status`);
  assert.equal(configResponse.status, 200);
  const configStatus = await configResponse.json();
  assert.deepEqual(Object.keys(configStatus).sort(), [
    'groqConfigured',
    'jiraConfigured',
    'ollamaConfigured'
  ]);
  assert.ok(Object.values(configStatus).every((value) => typeof value === 'boolean'));
});
