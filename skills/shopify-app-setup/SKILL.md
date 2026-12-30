---
name: shopify-app-setup
description: Configure or troubleshoot Shopify app installation, store connection, OAuth callbacks, changing tunnel URLs and webhook delivery for custom Shopify tools.
---

# Shopify app connections

Identify the app and its active development or deployed configuration. For multiple tools, match the app identifier, routes and environment to the correct project. Distinguish the shop domain, public app origin, callback route and webhook endpoint.

- Trace the connection from the launch link through the actual app routes to the return page. Compare configured redirect URLs with the exact scheme, hostname, port and path used by the running app. Check stale tunnel hosts after restarts. Report the precise field and URL to change with sensitive query values removed.
- Distinguish embedded launches from standalone browser redirects. Use the project's existing Shopify SDK for session handling. Keep store-specific sessions separate and secret values server-side.
- For webhooks, verify the requested event is supported for the project's API version using current official documentation. Distinguish an event about theme metadata from a change to an individual file. Trace the subscribed destination through to the handler and use the established SDK verification flow.
- Test the connection and a scoped read when available. Report which stages succeeded, including callback, session and data access. Treat deployment, changes to installed permissions and live event subscriptions as actions requiring user authorization.

Isolate the first failed stage using sanitized browser and server evidence. If the callback never reaches the server, check routing and tunnel configuration. If the callback succeeds but reads fail, inspect session persistence, selected shop and granted scopes before recommending a reinstall. Retest with a fresh launch.
