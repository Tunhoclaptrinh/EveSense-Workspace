/* eslint-env node */
function firebaseEmailAuth({ apiKey, projectId } = {}) {
  if (!apiKey && !projectId) return null;
  if (!/^AIza[\w-]{20,}$/.test(apiKey ?? '') || !/^[a-z][a-z0-9-]{4,29}$/.test(projectId ?? '')) {
    throw new Error('Configure FIREBASE_AUTH_API_KEY and FIREBASE_AUTH_PROJECT_ID together');
  }
  return {
    config: { apiKey },
    async identify(idToken) {
      if (typeof idToken !== 'string' || idToken.length > 8192) return null;
      let claims;
      try {
        const parts = idToken.split('.');
        if (parts.length !== 3) return null;
        claims = JSON.parse(Buffer.from(parts[1], 'base64url').toString('utf8'));
      } catch {
        return null;
      }
      // Firebase checks the signature and validity in accounts:lookup. Scope this exchange to this project and provider.
      if (claims?.aud !== projectId || claims.iss !== `https://securetoken.google.com/${projectId}` ||
          claims.firebase?.sign_in_provider !== 'password') return null;
      const response = await fetch(`https://identitytoolkit.googleapis.com/v1/accounts:lookup?key=${apiKey}`, {
        method: 'POST', redirect: 'error', signal: AbortSignal.timeout(8000),
        headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ idToken }),
      });
      if (response.status === 400 || response.status === 401) return null;
      if (!response.ok) throw new Error('Firebase account lookup unavailable');
      const { users } = await response.json();
      const user = Array.isArray(users) && users[0];
      if (!user || user.disabled || user.localId !== claims.sub || typeof user.localId !== 'string' ||
          typeof user.email !== 'string' || !/^[^\s@]+@gmail\.com$/i.test(user.email)) return null;
      if (user.emailVerified !== true) return 'verifyEmail';
      const email = user.email.toLowerCase();
      return { id: `firebase:${projectId}:${user.localId}`, email,
        name: typeof user.displayName === 'string' && user.displayName.trim() ? user.displayName.slice(0, 120) : email };
    },
  };
}

module.exports = { firebaseEmailAuth };
