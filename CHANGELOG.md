# Changelog

## [0.9.0](https://github.com/scalar/scalar-python/compare/v0.8.0...v0.9.0) (2026-12-30)


### ⚠ BREAKING CHANGES

* **api:** request-shape `POST v1/sdks/{p}/repositories.base_branch` — optional wrapper only in after (review: direction-dependent; read the hunk)
* **api:** request-shape POST v1/docs/{p}/publish.commit_sha — union on one side only (review: direction-dependent; read the hunk)

### Features

* **api:** add response-shape `GET v1/guides→[].signInExpirySeconds` ([a12c852](https://github.com/scalar/scalar-python/commit/a12c852214ed900b7909916b930c11c031f43977))
* **api:** update enum-values `POST v1/docs.provider` (+2 more changes) ([53dffe5](https://github.com/scalar/scalar-python/commit/53dffe586980aadfb72517d747565b9953c32df0))
* **api:** update request-shape POST v1/docs/{p}/publish.commit_sha ([a02fdc2](https://github.com/scalar/scalar-python/commit/a02fdc23c6bacd41d1fac477cf75373e0fdd0d2a))
* **api:** update SDK surface (12 changes) ([b221518](https://github.com/scalar/scalar-python/commit/b221518b85fc8acd6b87b3dc9f155fcb06b07169))
* **api:** update SDK surface (2 changes) ([64087e8](https://github.com/scalar/scalar-python/commit/64087e879b18f435bb02f2957f99bc190dcbb2c5))
* **api:** update SDK surface (4 changes) ([56eb2e0](https://github.com/scalar/scalar-python/commit/56eb2e09b673fd20ed87667656426fe44966f3e5))
* **api:** update SDK surface (81 changes) ([dc4ff31](https://github.com/scalar/scalar-python/commit/dc4ff3153a3464ff0d04629b6db752c0d5687dc3))


### Chores

* **api:** update generated SDK content ([50d4b22](https://github.com/scalar/scalar-python/commit/50d4b22758b27c39254d468a450aa14899e87f3e))

## [0.8.0](https://github.com/scalar/scalar-python/compare/v0.7.0...v0.8.0) (2026-11-25)


### ⚠ BREAKING CHANGES

* **api:** request-shape POST v1/sdks.languages — optional wrapper only in after (review: direction-dependent; read the hunk)
* **api:** 31 breaking changes to the SDK surface.
    - operation-coverage DELETE v1/mcp/servers/{p} — operation only in before (breaking: the new snapshot no longer has it)
    - operation-coverage DELETE v1/mcp/servers/{p}/installations/{p} — operation only in before (breaking: the new snapshot no longer has it)
    - operation-coverage DELETE v1/mcp/servers/{p}/installations/{p}/access-group — operation only in before (breaking: the new snapshot no longer has it)
    - operation-coverage GET v1/mcp/servers/{p} — operation only in before (breaking: the new snapshot no longer has it)
    - operation-coverage GET v1/mcp/servers/{p}/installations — operation only in before (breaking: the new snapshot no longer has it)
    - operation-coverage GET v1/mcp/servers/{p}/installations/{p} — operation only in before (breaking: the new snapshot no longer has it)
    - operation-coverage PATCH v1/mcp/servers/{p} — operation only in before (breaking: the new snapshot no longer has it)
    - operation-coverage PATCH v1/mcp/servers/{p}/installations/{p} — operation only in before (breaking: the new snapshot no longer has it)
    - operation-coverage POST v1/mcp/servers/{p}/installations/{p}/access-group — operation only in before (breaking: the new snapshot no longer has it)
    - response-shape GET v1/mcp/servers→[].createdAt — primitive types differ (breaking: changed in a way existing callers can observe)
    - response-shape GET v1/mcp/servers→[].updatedAt — primitive types differ (breaking: changed in a way existing callers can observe)
    - response-shape GET v1/mcp/servers→[].id — field only in before (breaking: removed; uid, domain, namespace (and 1 more) appeared in its place, likely a rename)
    - response-shape POST v1/mcp/servers→.server.createdAt — primitive types differ (breaking: changed in a way existing callers can observe)
    - response-shape POST v1/mcp/servers→.server.updatedAt — primitive types differ (breaking: changed in a way existing callers can observe)
    - response-shape POST v1/mcp/servers→.server.id — field only in before (breaking: removed; uid, domain, namespace appeared in its place, likely a rename)
    - response-shape POST v1/mcp/servers→.installation — field only in before (breaking: the new snapshot no longer has it)
    - types-files types/mcp/mcp_installation.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files types/mcp/server_delete_response.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files types/mcp/server_update_params.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files types/mcp/servers/__init__.py — type file only in before (8 members: 0 matched by name and kind elsewhere in after, 8 not found) (breaking: the new snapshot no longer has it)
    - types-files types/mcp/servers/installation_create_access_group_params.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files types/mcp/servers/installation_create_access_group_response.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files types/mcp/servers/installation_delete_access_group_params.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files types/mcp/servers/installation_delete_access_group_response.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files types/mcp/servers/installation_delete_response.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files types/mcp/servers/installation_list_response.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files types/mcp/servers/installation_update_params.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-files types/mcp/servers/mcp_installation_list_item.py — type file only in before (1 member: 0 matched by name and kind elsewhere in after, 1 not found) (breaking: the new snapshot no longer has it)
    - types-classes types/mcp/__init__.py:McpInstallation — reexport only in before (breaking: the new snapshot no longer has it)
    - types-classes types/mcp/__init__.py:ServerDeleteResponse — reexport only in before (breaking: the new snapshot no longer has it)
    - types-classes types/mcp/__init__.py:ServerUpdateParams — reexport only in before (breaking: the new snapshot no longer has it)
* **api:** 9 breaking changes to the SDK surface.
    - Added required property `sdk.current`.
    - Property `sdk.currentVersion` type changed from `version` to `string`.
    - Added required property `sdk.latestVersion`.
    - Removed optional property `sdk.apiVersion`.
    - Property `sdk_version.version` type changed from `version` to `string`.
    - Property `sdk_version.createdAt` is now required.
    - Removed required property `sdk_version.apiVersion`.
    - Removed required property `sdk_version.status`.
    - Removed optional property `sdk_version.publishedAt`.
* **api:** Added required property `github_project.chatInsightsEnabled`.
* **api:** 3 breaking changes to the SDK surface.
    - Property `api_document.tags` type changed from `string` to `unknown`.
    - Property `github_project.accessGroups` type changed from `string` to `unknown`.
    - Property `docs_project.accessGroups` type changed from `string` to `unknown`.
* **api:** 8 breaking changes to the SDK surface.
    - Removed body field `autoAddOperations` from `mcp.servers.update`.
    - Removed body field `isPrivate` from `mcp.servers.installations.update`.
    - Removed body field `loginPortalUid` from `mcp.servers.installations.update`.
    - Removed body field `documentAuth` from `mcp.servers.installations.update`.
    - Removed operation `mcp.servers.installations.create` (`POST /v1/mcp/servers/{id}/installations`).
    - Removed required property `mcp_server.autoAddOperations`.
    - Removed required property `mcp_installation.isPrivate`.
    - Removed required property `mcp_installation_list_item.isPrivate`.

### Features

* **api:** add property github_project.chatInsightsEnabled ([4959010](https://github.com/scalar/scalar-python/commit/495901009683ee1cdbf4d87740052975f827f428))
* **api:** add property sdk.current (+9 more changes) ([d14e5d6](https://github.com/scalar/scalar-python/commit/d14e5d6a92b6c4a308353b1f0a2836a99eb5ec65))
* **api:** update property api_document.tags (+3 more changes) ([f8318c0](https://github.com/scalar/scalar-python/commit/f8318c0e33dd5caf1489ea05b67d6c53aa91960c))
* **api:** update SDK surface (14 changes) ([fbe5ab5](https://github.com/scalar/scalar-python/commit/fbe5ab543a82a53093106e12ad58790168aef095))
* **api:** update SDK surface (3 changes) ([fb19ad6](https://github.com/scalar/scalar-python/commit/fb19ad6204c4ada9f4e40b709d58fe534dd27364))
* **api:** update SDK surface (3 changes) ([1cbd975](https://github.com/scalar/scalar-python/commit/1cbd9755c0b74235aa9aedf8e9303d1140da00ae))
* **api:** update SDK surface (4 changes) ([aa1e404](https://github.com/scalar/scalar-python/commit/aa1e4048054c02e012705922faf4ab90b46b607c))
* **api:** update SDK surface (40 changes) ([27688bb](https://github.com/scalar/scalar-python/commit/27688bb1af3f7772380ec38b85385f73a78d4cb9))


### Chores

* **api:** regenerate SDK ([6110007](https://github.com/scalar/scalar-python/commit/611000786f34da04ee00f0faab7e653ff23993ae))
* **api:** regenerate SDK ([acd3a29](https://github.com/scalar/scalar-python/commit/acd3a29b4db9f63fdc3f59ab10dc8d6e73b5aa58))
* **api:** regenerate SDK ([d50cde1](https://github.com/scalar/scalar-python/commit/d50cde172b9d5a13acfff3b2e64f8ff9bdab99b4))
* **api:** regenerate SDK ([254602d](https://github.com/scalar/scalar-python/commit/254602deccb95a2772ebe70c2dd4bbf9ea39da57))
* **api:** update generated SDK content ([d39ee92](https://github.com/scalar/scalar-python/commit/d39ee925c3e903fece5462611dfec925f61fbc1b))
* **api:** update generated SDK content ([78b319c](https://github.com/scalar/scalar-python/commit/78b319c8ce655b174bf745761dc7add761a30dfa))

## [0.7.0](https://github.com/scalar/scalar-python/compare/v0.6.0...v0.7.0) (2026-10-09)


### ⚠ BREAKING CHANGES

* **api:** Schema `method` changed from `enum(delete | get | head | …)` to `string`.
* **api:** Configuration of `oauth2` auth scheme `OAuth2` changed.
* **api:** 10 breaking changes to the SDK surface.
    - Removed operation `oAuth.oauthAuthorize` (`GET /v1/oauth/authorize`).
    - Removed operation `oAuth.oauthToken` (`POST /v1/oauth/token`).
    - Removed operation `oAuth.oauthRevoke` (`POST /v1/oauth/revoke`).
    - Removed operation `oAuth.oauthAuthorizationServerMetadata` (`GET /.well-known/oauth-authorization-server`).
    - Removed schema `oauth_token`.
    - Removed schema `oauth_scope`.
    - Removed schema `oauth_error`.
    - Removed schema `oauth_token_request`.
    - Removed schema `oauth_revoke_request`.
    - Removed schema `oauth_authorization_server_metadata`.
* **api:** 4 breaking changes to the SDK surface.
    - Property `api_document.tags` type changed from `unknown` to `string`.
    - Property `managed_doc_version.tools` type changed from `Array<object>` to `Array<object>`.
    - Property `github_project.accessGroups` type changed from `unknown` to `string`.
    - Property `docs_project.accessGroups` type changed from `unknown` to `string`.
* **api:** 10 breaking changes to the SDK surface.
    - Removed body field `lastKnownVersionSha` from `registry.updateApiDocumentVersion`.
    - Removed body field `lastKnownVersionSha` from `registry.createApiDocumentVersion`.
    - Response of `schemas.version.create` changed from `uid` to `none`.
    - Schema `slug` shape changed.
    - Schema `namespace` shape changed.
    - Added required property `managed_doc_version.endpointCount`.
    - Removed optional property `managed_doc_version.versionSha`.
    - Schema `method` shape changed.
    - Added required property `github_project.userInfoHookUrl`.
    - Added required property `github_project.analyticsEnabled`.

### Features

* **api:** add operation accessGroups.create (+66 more changes) ([7aa73d4](https://github.com/scalar/scalar-python/commit/7aa73d44e12f83d39d8fe7078105da6cf7d35b8e))
* **api:** remove operation oAuth.oauthAuthorize (+9 more changes) ([b5e8b3c](https://github.com/scalar/scalar-python/commit/b5e8b3c41c2427b70b8170cec76a3ba37cecf29f))
* **api:** update auth scheme OAuth2 (+1 more change) ([3c04d62](https://github.com/scalar/scalar-python/commit/3c04d629cf67fc580882c2bf825d805322890815))
* **api:** update property api_document.tags (+3 more changes) ([3ef83c6](https://github.com/scalar/scalar-python/commit/3ef83c6f4ccc5c82b3e1c9c04a9ee710eb658dfb))
* **api:** update schema method ([5a38437](https://github.com/scalar/scalar-python/commit/5a384370853ca9129eb35524646d354d8ab0cf1c))
* **api:** update SDK surface (15 changes) ([874874d](https://github.com/scalar/scalar-python/commit/874874d03fc26ce871f55ee603fff31740ada7e0))


### Chores

* **api:** update generated SDK content ([b4297bb](https://github.com/scalar/scalar-python/commit/b4297bb1090d83a4bf493a95e64daf5da46f5477))

## [0.6.0](https://github.com/scalar/scalar-python/compare/v0.5.0...v0.6.0) (2026-09-15)


### ⚠ BREAKING CHANGES

* **api:** Schema `timestamp` shape changed.

### Features

* **api:** update schema timestamp (+1 more change) ([7aebe8c](https://github.com/scalar/scalar-python/commit/7aebe8cf76fd7a56b0fb0bc1b0973701ff48ec97))


### Chores

* **api:** regenerate SDK ([efd744a](https://github.com/scalar/scalar-python/commit/efd744aaef3eb57938f18b575ba2d93f5e19d6eb))
* **api:** regenerate SDK ([8be2812](https://github.com/scalar/scalar-python/commit/8be2812c2ceda556512945883830d7fb25f7328e))
* **api:** update generated SDK content ([6945d09](https://github.com/scalar/scalar-python/commit/6945d096fc2417df5ea1989b776abda21be27318))

## [0.5.0](https://github.com/scalar/scalar-python/compare/v0.4.0...v0.5.0) (2026-08-28)


### ⚠ BREAKING CHANGES

* **api:** Renamed SDK from `ScalarApi` to `Scalar`.

### Features

* **api:** update SDK name ([d787c68](https://github.com/scalar/scalar-python/commit/d787c6833be3a8f11983bd7137f00d8c0d36a16e))


### Chores

* **api:** regenerate SDK ([e3346ee](https://github.com/scalar/scalar-python/commit/e3346ee1366606a30a1ce8a0096a4f1173c9679b))
* **api:** regenerate SDK ([71e2c52](https://github.com/scalar/scalar-python/commit/71e2c52e27e7d1e4c7f6cfe6b03cdb9ae80566fd))

## [0.4.0](https://github.com/scalar/scalar-python/compare/v0.3.4...v0.4.0) (2026-08-21)


### ⚠ BREAKING CHANGES

* **api:** Renamed SDK from `Scalar` to `ScalarApi`.
* **api:** 6 breaking changes to the SDK surface.
    - Renamed SDK from `ScalarApi` to `Scalar`.
    - Removed operation `schemas.version.retrieveSchema` (`GET /v1/schemas/{namespace}/{slug}/version/{semver}`).
    - Removed operation `schemas.version.deleteSchema` (`DELETE /v1/schemas/{namespace}/{slug}/version/{semver}`).
    - Removed operation `schemas.version.createSchema` (`POST /v1/schemas/{namespace}/{slug}/version`).
    - Removed operation `schemas.accessGroup.createSchema` (`POST /v1/schemas/{namespace}/{slug}/access-group`).
    - Removed operation `schemas.accessGroup.deleteSchema` (`DELETE /v1/schemas/{namespace}/{slug}/access-group`).

### Features

* **api:** update SDK name ([156e926](https://github.com/scalar/scalar-python/commit/156e92616882950a750ce49455a89c60f90f503e))
* **api:** update SDK name (+11 more changes) ([9b3dd40](https://github.com/scalar/scalar-python/commit/9b3dd40c025884baf2f7aca12ae15e33edbc030e))


### Chores

* **api:** update generated SDK content ([587ef06](https://github.com/scalar/scalar-python/commit/587ef06f85c6f8c531c2df965f3e6294e558b1f3))

## [0.3.4](https://github.com/scalar/scalar-python/compare/v0.3.3...v0.3.4) (2026-08-07)


### Chores

* **api:** regenerate SDK ([f61a1e9](https://github.com/scalar/scalar-python/commit/f61a1e94861b8722839998c630bfccb082a61541))

## [0.3.3](https://github.com/scalar/scalar-python/compare/v0.3.2...v0.3.3) (2026-08-07)


### Chores

* **api:** regenerate SDK ([bd41de9](https://github.com/scalar/scalar-python/commit/bd41de9d48cb9e92f4f559a670f7a5335d5dc385))

## [0.3.2](https://github.com/scalar/scalar-python/compare/v0.3.1...v0.3.2) (2026-07-28)


### Chores

* **api:** regenerate SDK ([099aa9f](https://github.com/scalar/scalar-python/commit/099aa9f8b3261e0ef995755200c397cfae9a0a80))
* **api:** update generated SDK content ([5d70014](https://github.com/scalar/scalar-python/commit/5d70014cc5b36aab6db5eaa4d487c4bd5b7258f0))
* **api:** update generated SDK content ([a06d6cc](https://github.com/scalar/scalar-python/commit/a06d6cc862a5f29399a26aedb7d6c5ad124e7ff7))

## [0.3.1](https://github.com/scalar/scalar-python/compare/v0.3.0...v0.3.1) (2026-07-27)


### Chores

* **api:** regenerate SDK ([b8e6439](https://github.com/scalar/scalar-python/commit/b8e6439d8c17f0b817e9e66abaee9e036a536f31))

## [0.3.0](https://github.com/scalar/scalar-python/compare/v0.2.0...v0.3.0) (2026-07-23)


### ⚠ BREAKING CHANGES

* **api:** 316 breaking changes to the SDK surface.
    - `400` error response of `registry.listAllApiDocuments` changed from `_400` to `400`.
    - `401` error response of `registry.listAllApiDocuments` changed from `_401` to `401`.
    - `403` error response of `registry.listAllApiDocuments` changed from `_403` to `403`.
    - `404` error response of `registry.listAllApiDocuments` changed from `_404` to `404`.
    - `422` error response of `registry.listAllApiDocuments` changed from `_422` to `422`.
    - `500` error response of `registry.listAllApiDocuments` changed from `_500` to `500`.
    - `400` error response of `registry.listApiDocuments` changed from `_400` to `400`.
    - `401` error response of `registry.listApiDocuments` changed from `_401` to `401`.
    - `403` error response of `registry.listApiDocuments` changed from `_403` to `403`.
    - `404` error response of `registry.listApiDocuments` changed from `_404` to `404`.
    - `422` error response of `registry.listApiDocuments` changed from `_422` to `422`.
    - `500` error response of `registry.listApiDocuments` changed from `_500` to `500`.
    - `400` error response of `registry.createApiDocument` changed from `_400` to `400`.
    - `401` error response of `registry.createApiDocument` changed from `_401` to `401`.
    - `403` error response of `registry.createApiDocument` changed from `_403` to `403`.
    - `404` error response of `registry.createApiDocument` changed from `_404` to `404`.
    - `422` error response of `registry.createApiDocument` changed from `_422` to `422`.
    - `500` error response of `registry.createApiDocument` changed from `_500` to `500`.
    - `400` error response of `registry.updateApiDocument` changed from `_400` to `400`.
    - `401` error response of `registry.updateApiDocument` changed from `_401` to `401`.
    - `403` error response of `registry.updateApiDocument` changed from `_403` to `403`.
    - `404` error response of `registry.updateApiDocument` changed from `_404` to `404`.
    - `422` error response of `registry.updateApiDocument` changed from `_422` to `422`.
    - `500` error response of `registry.updateApiDocument` changed from `_500` to `500`.
    - `400` error response of `registry.deleteApiDocument` changed from `_400` to `400`.
    - `401` error response of `registry.deleteApiDocument` changed from `_401` to `401`.
    - `403` error response of `registry.deleteApiDocument` changed from `_403` to `403`.
    - `404` error response of `registry.deleteApiDocument` changed from `_404` to `404`.
    - `422` error response of `registry.deleteApiDocument` changed from `_422` to `422`.
    - `500` error response of `registry.deleteApiDocument` changed from `_500` to `500`.
    - `400` error response of `registry.retrieveApiDocumentVersion` changed from `_400` to `400`.
    - `401` error response of `registry.retrieveApiDocumentVersion` changed from `_401` to `401`.
    - `403` error response of `registry.retrieveApiDocumentVersion` changed from `_403` to `403`.
    - `404` error response of `registry.retrieveApiDocumentVersion` changed from `_404` to `404`.
    - `422` error response of `registry.retrieveApiDocumentVersion` changed from `_422` to `422`.
    - `500` error response of `registry.retrieveApiDocumentVersion` changed from `_500` to `500`.
    - `400` error response of `registry.updateApiDocumentVersion` changed from `_400` to `400`.
    - `401` error response of `registry.updateApiDocumentVersion` changed from `_401` to `401`.
    - `403` error response of `registry.updateApiDocumentVersion` changed from `_403` to `403`.
    - `404` error response of `registry.updateApiDocumentVersion` changed from `_404` to `404`.
    - `422` error response of `registry.updateApiDocumentVersion` changed from `_422` to `422`.
    - `500` error response of `registry.updateApiDocumentVersion` changed from `_500` to `500`.
    - `400` error response of `registry.deleteApiDocumentVersion` changed from `_400` to `400`.
    - `401` error response of `registry.deleteApiDocumentVersion` changed from `_401` to `401`.
    - `403` error response of `registry.deleteApiDocumentVersion` changed from `_403` to `403`.
    - `404` error response of `registry.deleteApiDocumentVersion` changed from `_404` to `404`.
    - `422` error response of `registry.deleteApiDocumentVersion` changed from `_422` to `422`.
    - `500` error response of `registry.deleteApiDocumentVersion` changed from `_500` to `500`.
    - Response of `registry.listApiDocumentVersionMetadata` changed from `ManagedDocVersion` to `managed_doc_version`.
    - `400` error response of `registry.listApiDocumentVersionMetadata` changed from `_400` to `400`.
    - `401` error response of `registry.listApiDocumentVersionMetadata` changed from `_401` to `401`.
    - `403` error response of `registry.listApiDocumentVersionMetadata` changed from `_403` to `403`.
    - `404` error response of `registry.listApiDocumentVersionMetadata` changed from `_404` to `404`.
    - `422` error response of `registry.listApiDocumentVersionMetadata` changed from `_422` to `422`.
    - `500` error response of `registry.listApiDocumentVersionMetadata` changed from `_500` to `500`.
    - Response of `registry.createApiDocumentVersion` changed from `ManagedDocVersion` to `managed_doc_version`.
    - `400` error response of `registry.createApiDocumentVersion` changed from `_400` to `400`.
    - `401` error response of `registry.createApiDocumentVersion` changed from `_401` to `401`.
    - `403` error response of `registry.createApiDocumentVersion` changed from `_403` to `403`.
    - `404` error response of `registry.createApiDocumentVersion` changed from `_404` to `404`.
    - `422` error response of `registry.createApiDocumentVersion` changed from `_422` to `422`.
    - `500` error response of `registry.createApiDocumentVersion` changed from `_500` to `500`.
    - `400` error response of `registry.createApiDocumentAccessGroup` changed from `_400` to `400`.
    - `401` error response of `registry.createApiDocumentAccessGroup` changed from `_401` to `401`.
    - `403` error response of `registry.createApiDocumentAccessGroup` changed from `_403` to `403`.
    - `404` error response of `registry.createApiDocumentAccessGroup` changed from `_404` to `404`.
    - `422` error response of `registry.createApiDocumentAccessGroup` changed from `_422` to `422`.
    - `500` error response of `registry.createApiDocumentAccessGroup` changed from `_500` to `500`.
    - `400` error response of `registry.deleteApiDocumentAccessGroup` changed from `_400` to `400`.
    - `401` error response of `registry.deleteApiDocumentAccessGroup` changed from `_401` to `401`.
    - `403` error response of `registry.deleteApiDocumentAccessGroup` changed from `_403` to `403`.
    - `404` error response of `registry.deleteApiDocumentAccessGroup` changed from `_404` to `404`.
    - `422` error response of `registry.deleteApiDocumentAccessGroup` changed from `_422` to `422`.
    - `500` error response of `registry.deleteApiDocumentAccessGroup` changed from `_500` to `500`.
    - `400` error response of `schemas.list` changed from `_400` to `400`.
    - `401` error response of `schemas.list` changed from `_401` to `401`.
    - `403` error response of `schemas.list` changed from `_403` to `403`.
    - `404` error response of `schemas.list` changed from `_404` to `404`.
    - `422` error response of `schemas.list` changed from `_422` to `422`.
    - `500` error response of `schemas.list` changed from `_500` to `500`.
    - Response of `schemas.create` changed from `Uid` to `uid`.
    - `400` error response of `schemas.create` changed from `_400` to `400`.
    - `401` error response of `schemas.create` changed from `_401` to `401`.
    - `403` error response of `schemas.create` changed from `_403` to `403`.
    - `404` error response of `schemas.create` changed from `_404` to `404`.
    - `422` error response of `schemas.create` changed from `_422` to `422`.
    - `500` error response of `schemas.create` changed from `_500` to `500`.
    - `400` error response of `schemas.update` changed from `_400` to `400`.
    - `401` error response of `schemas.update` changed from `_401` to `401`.
    - `403` error response of `schemas.update` changed from `_403` to `403`.
    - `404` error response of `schemas.update` changed from `_404` to `404`.
    - `422` error response of `schemas.update` changed from `_422` to `422`.
    - `500` error response of `schemas.update` changed from `_500` to `500`.
    - `400` error response of `schemas.delete` changed from `_400` to `400`.
    - `401` error response of `schemas.delete` changed from `_401` to `401`.
    - `403` error response of `schemas.delete` changed from `_403` to `403`.
    - `404` error response of `schemas.delete` changed from `_404` to `404`.
    - `422` error response of `schemas.delete` changed from `_422` to `422`.
    - `500` error response of `schemas.delete` changed from `_500` to `500`.
    - `400` error response of `schemas.version.retrieveSchema` changed from `_400` to `400`.
    - `401` error response of `schemas.version.retrieveSchema` changed from `_401` to `401`.
    - `403` error response of `schemas.version.retrieveSchema` changed from `_403` to `403`.
    - `404` error response of `schemas.version.retrieveSchema` changed from `_404` to `404`.
    - `422` error response of `schemas.version.retrieveSchema` changed from `_422` to `422`.
    - `500` error response of `schemas.version.retrieveSchema` changed from `_500` to `500`.
    - `400` error response of `schemas.version.deleteSchema` changed from `_400` to `400`.
    - `401` error response of `schemas.version.deleteSchema` changed from `_401` to `401`.
    - `403` error response of `schemas.version.deleteSchema` changed from `_403` to `403`.
    - `404` error response of `schemas.version.deleteSchema` changed from `_404` to `404`.
    - `422` error response of `schemas.version.deleteSchema` changed from `_422` to `422`.
    - `500` error response of `schemas.version.deleteSchema` changed from `_500` to `500`.
    - Response of `schemas.version.createSchema` changed from `Uid` to `uid`.
    - `400` error response of `schemas.version.createSchema` changed from `_400` to `400`.
    - `401` error response of `schemas.version.createSchema` changed from `_401` to `401`.
    - `403` error response of `schemas.version.createSchema` changed from `_403` to `403`.
    - `404` error response of `schemas.version.createSchema` changed from `_404` to `404`.
    - `422` error response of `schemas.version.createSchema` changed from `_422` to `422`.
    - `500` error response of `schemas.version.createSchema` changed from `_500` to `500`.
    - `400` error response of `schemas.accessGroup.createSchema` changed from `_400` to `400`.
    - `401` error response of `schemas.accessGroup.createSchema` changed from `_401` to `401`.
    - `403` error response of `schemas.accessGroup.createSchema` changed from `_403` to `403`.
    - `404` error response of `schemas.accessGroup.createSchema` changed from `_404` to `404`.
    - `422` error response of `schemas.accessGroup.createSchema` changed from `_422` to `422`.
    - `500` error response of `schemas.accessGroup.createSchema` changed from `_500` to `500`.
    - `400` error response of `schemas.accessGroup.deleteSchema` changed from `_400` to `400`.
    - `401` error response of `schemas.accessGroup.deleteSchema` changed from `_401` to `401`.
    - `403` error response of `schemas.accessGroup.deleteSchema` changed from `_403` to `403`.
    - `404` error response of `schemas.accessGroup.deleteSchema` changed from `_404` to `404`.
    - `422` error response of `schemas.accessGroup.deleteSchema` changed from `_422` to `422`.
    - `500` error response of `schemas.accessGroup.deleteSchema` changed from `_500` to `500`.
    - `400` error response of `loginPortals.retrieve` changed from `_400` to `400`.
    - `401` error response of `loginPortals.retrieve` changed from `_401` to `401`.
    - `403` error response of `loginPortals.retrieve` changed from `_403` to `403`.
    - `404` error response of `loginPortals.retrieve` changed from `_404` to `404`.
    - `422` error response of `loginPortals.retrieve` changed from `_422` to `422`.
    - `500` error response of `loginPortals.retrieve` changed from `_500` to `500`.
    - `400` error response of `loginPortals.update` changed from `_400` to `400`.
    - `401` error response of `loginPortals.update` changed from `_401` to `401`.
    - `403` error response of `loginPortals.update` changed from `_403` to `403`.
    - `404` error response of `loginPortals.update` changed from `_404` to `404`.
    - `422` error response of `loginPortals.update` changed from `_422` to `422`.
    - `500` error response of `loginPortals.update` changed from `_500` to `500`.
    - `400` error response of `loginPortals.delete` changed from `_400` to `400`.
    - `401` error response of `loginPortals.delete` changed from `_401` to `401`.
    - `403` error response of `loginPortals.delete` changed from `_403` to `403`.
    - `404` error response of `loginPortals.delete` changed from `_404` to `404`.
    - `422` error response of `loginPortals.delete` changed from `_422` to `422`.
    - `500` error response of `loginPortals.delete` changed from `_500` to `500`.
    - Response of `loginPortals.create` changed from `Uid` to `uid`.
    - `400` error response of `loginPortals.create` changed from `_400` to `400`.
    - `401` error response of `loginPortals.create` changed from `_401` to `401`.
    - `403` error response of `loginPortals.create` changed from `_403` to `403`.
    - `404` error response of `loginPortals.create` changed from `_404` to `404`.
    - `422` error response of `loginPortals.create` changed from `_422` to `422`.
    - `500` error response of `loginPortals.create` changed from `_500` to `500`.
    - `400` error response of `loginPortals.list` changed from `_400` to `400`.
    - `401` error response of `loginPortals.list` changed from `_401` to `401`.
    - `403` error response of `loginPortals.list` changed from `_403` to `403`.
    - `404` error response of `loginPortals.list` changed from `_404` to `404`.
    - `422` error response of `loginPortals.list` changed from `_422` to `422`.
    - `500` error response of `loginPortals.list` changed from `_500` to `500`.
    - `400` error response of `rules.listRulesets` changed from `_400` to `400`.
    - `401` error response of `rules.listRulesets` changed from `_401` to `401`.
    - `403` error response of `rules.listRulesets` changed from `_403` to `403`.
    - `404` error response of `rules.listRulesets` changed from `_404` to `404`.
    - `422` error response of `rules.listRulesets` changed from `_422` to `422`.
    - `500` error response of `rules.listRulesets` changed from `_500` to `500`.
    - Response of `rules.createRuleset` changed from `Uid` to `uid`.
    - `400` error response of `rules.createRuleset` changed from `_400` to `400`.
    - `401` error response of `rules.createRuleset` changed from `_401` to `401`.
    - `403` error response of `rules.createRuleset` changed from `_403` to `403`.
    - `404` error response of `rules.createRuleset` changed from `_404` to `404`.
    - `422` error response of `rules.createRuleset` changed from `_422` to `422`.
    - `500` error response of `rules.createRuleset` changed from `_500` to `500`.
    - `400` error response of `rules.updateRuleset` changed from `_400` to `400`.
    - `401` error response of `rules.updateRuleset` changed from `_401` to `401`.
    - `403` error response of `rules.updateRuleset` changed from `_403` to `403`.
    - `404` error response of `rules.updateRuleset` changed from `_404` to `404`.
    - `422` error response of `rules.updateRuleset` changed from `_422` to `422`.
    - `500` error response of `rules.updateRuleset` changed from `_500` to `500`.
    - `400` error response of `rules.deleteRuleset` changed from `_400` to `400`.
    - `401` error response of `rules.deleteRuleset` changed from `_401` to `401`.
    - `403` error response of `rules.deleteRuleset` changed from `_403` to `403`.
    - `404` error response of `rules.deleteRuleset` changed from `_404` to `404`.
    - `422` error response of `rules.deleteRuleset` changed from `_422` to `422`.
    - `500` error response of `rules.deleteRuleset` changed from `_500` to `500`.
    - `400` error response of `rules.retrieveRulesetDocument` changed from `_400` to `400`.
    - `401` error response of `rules.retrieveRulesetDocument` changed from `_401` to `401`.
    - `403` error response of `rules.retrieveRulesetDocument` changed from `_403` to `403`.
    - `404` error response of `rules.retrieveRulesetDocument` changed from `_404` to `404`.
    - `422` error response of `rules.retrieveRulesetDocument` changed from `_422` to `422`.
    - `500` error response of `rules.retrieveRulesetDocument` changed from `_500` to `500`.
    - `400` error response of `rules.createRulesetAccessGroup` changed from `_400` to `400`.
    - `401` error response of `rules.createRulesetAccessGroup` changed from `_401` to `401`.
    - `403` error response of `rules.createRulesetAccessGroup` changed from `_403` to `403`.
    - `404` error response of `rules.createRulesetAccessGroup` changed from `_404` to `404`.
    - `422` error response of `rules.createRulesetAccessGroup` changed from `_422` to `422`.
    - `500` error response of `rules.createRulesetAccessGroup` changed from `_500` to `500`.
    - `400` error response of `rules.deleteRulesetAccessGroup` changed from `_400` to `400`.
    - `401` error response of `rules.deleteRulesetAccessGroup` changed from `_401` to `401`.
    - `403` error response of `rules.deleteRulesetAccessGroup` changed from `_403` to `403`.
    - `404` error response of `rules.deleteRulesetAccessGroup` changed from `_404` to `404`.
    - `422` error response of `rules.deleteRulesetAccessGroup` changed from `_422` to `422`.
    - `500` error response of `rules.deleteRulesetAccessGroup` changed from `_500` to `500`.
    - `400` error response of `themes.list` changed from `_400` to `400`.
    - `401` error response of `themes.list` changed from `_401` to `401`.
    - `403` error response of `themes.list` changed from `_403` to `403`.
    - `404` error response of `themes.list` changed from `_404` to `404`.
    - `422` error response of `themes.list` changed from `_422` to `422`.
    - `500` error response of `themes.list` changed from `_500` to `500`.
    - Response of `themes.create` changed from `Uid` to `uid`.
    - `400` error response of `themes.create` changed from `_400` to `400`.
    - `401` error response of `themes.create` changed from `_401` to `401`.
    - `403` error response of `themes.create` changed from `_403` to `403`.
    - `404` error response of `themes.create` changed from `_404` to `404`.
    - `422` error response of `themes.create` changed from `_422` to `422`.
    - `500` error response of `themes.create` changed from `_500` to `500`.
    - `400` error response of `themes.update` changed from `_400` to `400`.
    - `401` error response of `themes.update` changed from `_401` to `401`.
    - `403` error response of `themes.update` changed from `_403` to `403`.
    - `404` error response of `themes.update` changed from `_404` to `404`.
    - `422` error response of `themes.update` changed from `_422` to `422`.
    - `500` error response of `themes.update` changed from `_500` to `500`.
    - `400` error response of `themes.replaceDocument` changed from `_400` to `400`.
    - `401` error response of `themes.replaceDocument` changed from `_401` to `401`.
    - `403` error response of `themes.replaceDocument` changed from `_403` to `403`.
    - `404` error response of `themes.replaceDocument` changed from `_404` to `404`.
    - `422` error response of `themes.replaceDocument` changed from `_422` to `422`.
    - `500` error response of `themes.replaceDocument` changed from `_500` to `500`.
    - `400` error response of `themes.delete` changed from `_400` to `400`.
    - `401` error response of `themes.delete` changed from `_401` to `401`.
    - `403` error response of `themes.delete` changed from `_403` to `403`.
    - `404` error response of `themes.delete` changed from `_404` to `404`.
    - `422` error response of `themes.delete` changed from `_422` to `422`.
    - `500` error response of `themes.delete` changed from `_500` to `500`.
    - `400` error response of `themes.retrieve` changed from `_400` to `400`.
    - `401` error response of `themes.retrieve` changed from `_401` to `401`.
    - `403` error response of `themes.retrieve` changed from `_403` to `403`.
    - `404` error response of `themes.retrieve` changed from `_404` to `404`.
    - `422` error response of `themes.retrieve` changed from `_422` to `422`.
    - `500` error response of `themes.retrieve` changed from `_500` to `500`.
    - `400` error response of `teams.list` changed from `_400` to `400`.
    - `401` error response of `teams.list` changed from `_401` to `401`.
    - `403` error response of `teams.list` changed from `_403` to `403`.
    - `404` error response of `teams.list` changed from `_404` to `404`.
    - `422` error response of `teams.list` changed from `_422` to `422`.
    - `500` error response of `teams.list` changed from `_500` to `500`.
    - `400` error response of `scalarDocs.listGuides` changed from `_400` to `400`.
    - `401` error response of `scalarDocs.listGuides` changed from `_401` to `401`.
    - `403` error response of `scalarDocs.listGuides` changed from `_403` to `403`.
    - `404` error response of `scalarDocs.listGuides` changed from `_404` to `404`.
    - `422` error response of `scalarDocs.listGuides` changed from `_422` to `422`.
    - `500` error response of `scalarDocs.listGuides` changed from `_500` to `500`.
    - `400` error response of `scalarDocs.createGuide` changed from `_400` to `400`.
    - `401` error response of `scalarDocs.createGuide` changed from `_401` to `401`.
    - `403` error response of `scalarDocs.createGuide` changed from `_403` to `403`.
    - `404` error response of `scalarDocs.createGuide` changed from `_404` to `404`.
    - `422` error response of `scalarDocs.createGuide` changed from `_422` to `422`.
    - `500` error response of `scalarDocs.createGuide` changed from `_500` to `500`.
    - `400` error response of `scalarDocs.publishGuide` changed from `_400` to `400`.
    - `401` error response of `scalarDocs.publishGuide` changed from `_401` to `401`.
    - `403` error response of `scalarDocs.publishGuide` changed from `_403` to `403`.
    - `404` error response of `scalarDocs.publishGuide` changed from `_404` to `404`.
    - `422` error response of `scalarDocs.publishGuide` changed from `_422` to `422`.
    - `500` error response of `scalarDocs.publishGuide` changed from `_500` to `500`.
    - `400` error response of `namespaces.list` changed from `_400` to `400`.
    - `401` error response of `namespaces.list` changed from `_401` to `401`.
    - `403` error response of `namespaces.list` changed from `_403` to `403`.
    - `404` error response of `namespaces.list` changed from `_404` to `404`.
    - `422` error response of `namespaces.list` changed from `_422` to `422`.
    - `500` error response of `namespaces.list` changed from `_500` to `500`.
    - `400` error response of `authentication.exchangePersonalToken` changed from `_400` to `400`.
    - `401` error response of `authentication.exchangePersonalToken` changed from `_401` to `401`.
    - `403` error response of `authentication.exchangePersonalToken` changed from `_403` to `403`.
    - `404` error response of `authentication.exchangePersonalToken` changed from `_404` to `404`.
    - `422` error response of `authentication.exchangePersonalToken` changed from `_422` to `422`.
    - `500` error response of `authentication.exchangePersonalToken` changed from `_500` to `500`.
    - Response of `authentication.listCurrentUser` changed from `User` to `user`.
    - `400` error response of `authentication.listCurrentUser` changed from `_400` to `400`.
    - `401` error response of `authentication.listCurrentUser` changed from `_401` to `401`.
    - `403` error response of `authentication.listCurrentUser` changed from `_403` to `403`.
    - `404` error response of `authentication.listCurrentUser` changed from `_404` to `404`.
    - `422` error response of `authentication.listCurrentUser` changed from `_422` to `422`.
    - `500` error response of `authentication.listCurrentUser` changed from `_500` to `500`.
    - Removed schema `_400`.
    - Removed schema `_401`.
    - Removed schema `_403`.
    - Removed schema `_404`.
    - Removed schema `_422`.
    - Removed schema `_500`.
    - Removed schema `ApiDocument`.
    - Removed schema `Nanoid`.
    - Removed schema `Version`.
    - Removed schema `Slug`.
    - Removed schema `Namespace`.
    - Removed schema `ManagedDocVersion`.
    - Removed schema `Method`.
    - Removed schema `AccessGroup`.
    - Removed schema `Schema`.
    - Removed schema `ManagedSchemaVersion`.
    - Removed schema `Timestamp`.
    - Removed schema `Uid`.
    - Removed schema `LoginPortalEmail`.
    - Removed schema `LoginPortalPage`.
    - Removed schema `LoginPortal`.
    - Removed schema `Rule`.
    - Removed schema `Theme`.
    - Removed schema `Team`.
    - Removed schema `TeamName`.
    - Removed schema `TeamImage`.
    - Removed schema `GithubProject`.
    - Removed schema `ActiveDeployment`.
    - Removed schema `GithubProjectRepository`.
    - Removed schema `Email`.
    - Removed schema `TeamSummary`.
    - Removed schema `User`.

### Features

* **api:** update SDK surface (349 changes) ([9bd5002](https://github.com/scalar/scalar-python/commit/9bd50023b9158aa5846d56b749a3ea8529a4cd99))

## [0.2.0](https://github.com/scalar/scalar-python/compare/v0.1.0...v0.2.0) (2026-07-20)


### Features

* **api:** initial SDK generation ([5ab130a](https://github.com/scalar/scalar-python/commit/5ab130a4de7648b7aaddc476f9f96c5479b66ad0))
