# Nylas CLI — When the keyring is unavailable

I created the original Nylas CLI in Go for email, calendars, contacts and webhooks. I separated credential storage from command logic so developers could test how commands handle missing credentials without a live account.

## The problem

On a headless machine, a command can fail because the OS keyring is unavailable. Signing in again won’t fix an unavailable keyring.

## Design

I separated credential storage from Go command logic with a SecretStore interface. Commands can distinguish an unavailable keyring from a missing token. A mock lets developers test both cases locally.

```mermaid
flowchart LR
    A["CLI command"] --> B["SecretStore"] --> C["OS keyring or test mock"]
```

## Decision

The interface gives command authors a way to distinguish unavailable storage from missing credentials. The original release workflow ran Go tests before packaging with GoReleaser.

## Limits

Mocks exercise command behavior. Desktop keyring compatibility still needs integration tests. The original repository is archived and development moved to the Nylas organization.

## Evidence

[Source code](https://github.com/nylas/cli) · [Original repository](https://github.com/mqasimca/nylas) · [SecretStore interface](https://github.com/mqasimca/nylas/blob/19be9a16742ceb1ff60387ff531901aaf8954566/internal/ports/secrets.go) · [Release workflow](https://github.com/mqasimca/nylas/blob/19be9a16742ceb1ff60387ff531901aaf8954566/.github/workflows/release.yml)

[Back to résumé](../README.md)
