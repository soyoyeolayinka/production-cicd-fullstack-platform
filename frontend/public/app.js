async function load() {
  const health = await fetch('/health').then(r => r.json());
  document.getElementById('status').textContent = `${health.status} (${health.environment})`;
  const release = await fetch('/api/releases').then(r => r.json());
  document.getElementById('release').textContent = JSON.stringify(release, null, 2);
}
load().catch(error => { document.getElementById('status').textContent = `unavailable: ${error.message}`; });
