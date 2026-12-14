# Optional universal account setup (deployment administrator)

Public research and pricing work without an account. Do not commit secrets or share them in chat.

1. In the existing Motherboard Supabase project, register a new confidential OAuth 2.1 client named Materia, using the exact redirect URI `https://materia-global.streamlit.app/oauth2callback`. Keep the existing authorization path and MFA controls intact.
2. In Streamlit Community Cloud, open Materia's app settings and Secrets. Add the following TOML with actual values copied securely from the client registration and a fresh independent random cookie secret of at least 32 bytes:

```toml
MATERIA_ACCOUNT_ENABLED = "1"
[auth]
redirect_uri = "https://materia-global.streamlit.app/oauth2callback"
cookie_secret = "REPLACE_WITH_RANDOM_SECRET"
client_id = "REPLACE_WITH_MATERIA_CLIENT_ID"
client_secret = "REPLACE_WITH_MATERIA_CLIENT_SECRET"
server_metadata_url = "https://jrlxluvsmljcpvxuhgfd.supabase.co/auth/v1/.well-known/openid-configuration"
expose_tokens = ["access"]
client_kwargs = { code_challenge_method = "S256", token_endpoint_auth_method = "client_secret_basic", scope = "openid profile email", prompt = "consent" }
```

The optional login requires a complete configuration with the pinned callback and provider URL. If the separate activation flag is absent, a complete configuration can activate login; an explicit flag of "0" always disables it. Credential validity is still verified by the provider during sign-in. If the account configuration fails, set MATERIA_ACCOUNT_ENABLED to "0" to preserve public access. Do not reuse Studio's client secret or cookie secret. The Motherboard source query parameter is not authentication and does not grant access to projects.

Acceptance: guest sees public content; existing user signs in through the Motherboard consent flow; a second account cannot see the first account's projects; project changes are visible in the other laboratories after refresh; sign-out removes private data from view. Test market workbook download independently. No live session verification has been completed here.
