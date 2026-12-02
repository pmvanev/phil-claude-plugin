# Rotating the API keys

This page is for the on-call engineer who rotates the service's API keys each quarter.

The rotation script creates a new key, stores it in the vault and revokes the old one.
It accepts a key for staging, production or the sandbox.
Before you start, confirm vault access, the rotation script, and a quiet hour on the dashboard.

The script reads and updates the key table.
It prints `rotated: billing, search and auth` when it finishes.
The first version of this page said "create, store and revoke the keys", and readers asked which step came first.

Three people sign off: the engineer, who runs the script; the lead, who checks the vault; and the owner, who confirms the services recovered.
