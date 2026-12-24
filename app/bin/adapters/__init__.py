"""适配器注册表：每个应用一个适配器，负责健康检查 URL 与 webhook 事件解析。"""

from . import beszel, changedetection, gitea, grist, immich, miniflux, n8n, nextcloud, notify, outline, paperless, pocketbase, searxng, tooljet, uptime_kuma, vaultwarden, wekan

ADAPTERS = {
    "beszel": beszel,
    "changedetection": changedetection,
    "gitea": gitea,
    "grist": grist,
    "immich": immich,
    "miniflux": miniflux,
    "n8n": n8n,
    "nextcloud": nextcloud,
    "paperless": paperless,
    "searxng": searxng,
    "tooljet": tooljet,
    "notify": notify,
    "outline": outline,
    "pocketbase": pocketbase,
    "uptime-kuma": uptime_kuma,
    "vaultwarden": vaultwarden,
    "wekan": wekan,
}

DEFAULT_ADAPTER = wekan


def load_adapter(name: str):
    return ADAPTERS.get(str(name or "").strip().lower(), DEFAULT_ADAPTER)
