# ReCasaOS app catalogue

**286 apps**, merged from the sources below by `catalogue/build.py` and rebuilt every night.
`store/recasaos.zip` is the store a ReCasaOS box fetches. Apps keep their upstream compose file unchanged;
`catalogue.json` records the origin of each one and `LICENSES/` holds each source's licence text.
The licence of a source covers its compose files, not the software they install.

| Source (priority order) | Licence | This build | Apps kept |
|---|---|---|---|
| [IceWhaleTech CasaOS-AppStore](https://github.com/IceWhaleTech/CasaOS-AppStore) | Apache-2.0 | fetched | 181 |
| [RoqueOS containers list](https://github.com/roqueribeiro/roqueos-containers-list) | MIT | fetched | 44 |
| [Big Bear CasaOS (ReCasaOS fork)](https://github.com/ReCasaOS/big-bear-casaos) | MIT | fetched | 61 |

When two sources ship the same app id, the one higher in the table wins. An app is dropped when its compose
file is invalid, needs values generated at install that a box cannot generate yet, or a registry
says one of its images does not exist.

## Duplicates resolved (113)
- `2fauth`: kept from `icewhale`, also in `roqueos`
- `actualbudget`: kept from `icewhale`, also in `roqueos`
- `adguard-home`: kept from `icewhale`, also in `roqueos`
- `adminer`: kept from `icewhale`, also in `roqueos`
- `albyhub`: kept from `icewhale`, also in `roqueos`
- `alist`: kept from `icewhale`, also in `roqueos`
- `anaconda3`: kept from `icewhale`, also in `roqueos`
- `anythingllm`: kept from `icewhale`, also in `roqueos`
- `audiobookshelf`: kept from `icewhale`, also in `roqueos`
- `autobrr`: kept from `icewhale`, also in `roqueos`
- `bazarr`: kept from `icewhale`, also in `roqueos`
- `beaverhabittracker`: kept from `icewhale`, also in `roqueos`
- `bentopdf`: kept from `icewhale`, also in `roqueos`
- `calibre-web`: kept from `icewhale`, also in `roqueos`
- `chatgpt-next-web`: kept from `icewhale`, also in `roqueos`
- `cloudbeaver`: kept from `icewhale`, also in `roqueos`
- `cloudflared`: kept from `icewhale`, also in `roqueos`
- `copyparty`: kept from `icewhale`, also in `roqueos`
- `crafty`: kept from `icewhale`, also in `roqueos`
- `databag`: kept from `icewhale`, also in `roqueos`
- `ddns-go`: kept from `icewhale`, also in `roqueos`
- `ddns-updater`: kept from `icewhale`, also in `roqueos`
- `deepseek-ocr-nvidia`: kept from `icewhale`, also in `roqueos`
- `deluge`: kept from `icewhale`, also in `roqueos`
- `downtify`: kept from `icewhale`, also in `roqueos`
- `duckdns`: kept from `icewhale`, also in `roqueos`
- `emby`: kept from `icewhale`, also in `roqueos`
- `emby-nvidia`: kept from `icewhale`, also in `roqueos`
- `esphome`: kept from `icewhale`, also in `roqueos`
- `excalidraw`: kept from `icewhale`, also in `roqueos`
- `fileflows`: kept from `icewhale`, also in `roqueos`
- `flaresolverr`: kept from `icewhale`, also in `roqueos`
- `freshrss`: kept from `icewhale`, also in `roqueos`
- `gateway-go`: kept from `icewhale`, also in `roqueos`
- `gitea`: kept from `icewhale`, also in `roqueos`
- `glances`: kept from `icewhale`, also in `roqueos`
- `gopeed`: kept from `icewhale`, also in `roqueos`
- `handbrake`: kept from `icewhale`, also in `roqueos`
- `homeassistant`: kept from `icewhale`, also in `roqueos`
- `homebridge`: kept from `icewhale`, also in `roqueos`
- `hugo`: kept from `icewhale`, also in `roqueos`
- `icewhale-stable-diffusion-webui`: kept from `icewhale`, also in `roqueos`
- `index-tts`: kept from `icewhale`, also in `roqueos`
- `index-tts-nvidia`: kept from `icewhale`, also in `roqueos`
- `jackett`: kept from `icewhale`, also in `roqueos`
- `jdownloader2`: kept from `icewhale`, also in `roqueos`
- `jellyfin`: kept from `icewhale`, also in `roqueos`
- `jellyfin-nvidia`: kept from `icewhale`, also in `roqueos`
- `jellyseerr`: kept from `icewhale`, also in `roqueos`
- `jenkins`: kept from `icewhale`, also in `roqueos`
- `kavita`: kept from `icewhale`, also in `roqueos`
- `komga`: kept from `icewhale`, also in `roqueos`
- `label-studio`: kept from `icewhale`, also in `roqueos`
- `lazylibrarian`: kept from `icewhale`, also in `roqueos`
- `lidarr`: kept from `icewhale`, also in `roqueos`
- `llama-factory-nvidia`: kept from `icewhale`, also in `roqueos`
- `lucky`: kept from `icewhale`, also in `roqueos`
- `lyrionmusicserver`: kept from `icewhale`, also in `roqueos`
- `medusa`: kept from `icewhale`, also in `roqueos`
- `memos`: kept from `icewhale`, also in `roqueos`
- `mongodb`: kept from `icewhale`, also in `roqueos`
- `mongodb4`: kept from `icewhale`, also in `roqueos`
- `motioneye`: kept from `icewhale`, also in `roqueos`
- `mylar3`: kept from `icewhale`, also in `roqueos`
- `myspeed`: kept from `icewhale`, also in `roqueos`
- `n8n`: kept from `icewhale`, also in `roqueos`
- `navidrome`: kept from `icewhale`, also in `roqueos`
- `netbird`: kept from `icewhale`, also in `roqueos`
- `netdata`: kept from `icewhale`, also in `roqueos`
- `nextcloud`: kept from `icewhale`, also in `roqueos`
- `node-red`: kept from `icewhale`, also in `roqueos`
- `obsidian`: kept from `icewhale`, also in `roqueos`
- `ollama`: kept from `icewhale`, also in `roqueos`
- `ollama-nvidia`: kept from `icewhale`, also in `roqueos`
- `ombi`: kept from `icewhale`, also in `roqueos`
- `open-webui-ollama`: kept from `icewhale`, also in `roqueos`
- `openhab`: kept from `icewhale`, also in `roqueos`
- `openhands`: kept from `icewhale`, also in `roqueos`
- `openspeedtest`: kept from `icewhale`, also in `roqueos`
- `opodsync`: kept from `icewhale`, also in `roqueos`
- `peanut`: kept from `icewhale`, also in `roqueos`
- `pinchflat`: kept from `icewhale`, also in `roqueos`
- `playit-agent`: kept from `icewhale`, also in `roqueos`
- `plex`: kept from `icewhale`, also in `roqueos`
- `plex-nvidia`: kept from `icewhale`, also in `roqueos`
- `pocketbase`: kept from `icewhale`, also in `roqueos`
- `podfetch`: kept from `icewhale`, also in `roqueos`
- `portainer`: kept from `icewhale`, also in `roqueos`
- `prowlarr`: kept from `icewhale`, also in `roqueos`
- `pyload`: kept from `icewhale`, also in `roqueos`
- `qbittorrent`: kept from `icewhale`, also in `roqueos`
- `radarr`: kept from `icewhale`, also in `roqueos`
- `rdtclient`: kept from `icewhale`, also in `roqueos`
- `resilio-sync`: kept from `icewhale`, also in `roqueos`
- `retroarch`: kept from `icewhale`, also in `roqueos`
- `roonserver`: kept from `icewhale`, also in `roqueos`
- `sabnzbd`: kept from `icewhale`, also in `roqueos`
- `sickchill`: kept from `icewhale`, also in `roqueos`
- `smokeping`: kept from `icewhale`, also in `roqueos`
- `sonarr`: kept from `icewhale`, also in `roqueos`
- `stremio`: kept from `icewhale`, also in `roqueos`
- `swingmusic`: kept from `icewhale`, also in `roqueos`
- `syncthing`: kept from `icewhale`, also in `roqueos`
- `tailscale`: kept from `icewhale`, also in `roqueos`
- `tautulli`: kept from `icewhale`, also in `roqueos`
- `threadfin`: kept from `icewhale`, also in `roqueos`
- `trilium`: kept from `icewhale`, also in `roqueos`
- `uptimekuma`: kept from `icewhale`, also in `roqueos`
- `v2raya`: kept from `icewhale`, also in `roqueos`
- `vaultwarden`: kept from `icewhale`, also in `roqueos`
- `virt-manager`: kept from `icewhale`, also in `roqueos`
- `vocechat`: kept from `icewhale`, also in `roqueos`
- `wallabag`: kept from `icewhale`, also in `roqueos`

## Dropped (67)
- `Activepieces` (roqueos): needs values generated at install (x-roqueos.gerar)
- `ArchiveBox` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Authentik` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Blinko` (roqueos): needs values generated at install (x-roqueos.gerar)
- `BookStack` (roqueos): needs values generated at install (x-roqueos.gerar)
- `CodeServer` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Collabora` (roqueos): needs values generated at install (x-roqueos.gerar)
- `ConvertX` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Docmost` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Duplicati` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Etherpad` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Firefly` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Frigate` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Ghostfolio` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Gotify` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Grafana` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Healthchecks` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Immich` (roqueos): needs values generated at install (x-roqueos.gerar)
- `InfluxDB` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Joplin` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Karakeep` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Kopia` (roqueos): needs values generated at install (x-roqueos.gerar)
- `LangFlow` (roqueos): needs values generated at install (x-roqueos.gerar)
- `LibreChat` (roqueos): needs values generated at install (x-roqueos.gerar)
- `LibreDBStudio` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Linkding` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Linkwarden` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Lychee` (roqueos): needs values generated at install (x-roqueos.gerar)
- `MariaDB` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Mattermost` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Meilisearch` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Microbin` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Monica` (roqueos): needs values generated at install (x-roqueos.gerar)
- `NginxProxyManager` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Nocodb` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Nzbget` (roqueos): needs values generated at install (x-roqueos.gerar)
- `OnlyOffice` (roqueos): needs values generated at install (x-roqueos.gerar)
- `OpenClaw` (roqueos): needs values generated at install (x-roqueos.gerar)
- `OpenList` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Outline` (roqueos): needs values generated at install (x-roqueos.gerar)
- `PaperlessNgx` (roqueos): needs values generated at install (x-roqueos.gerar)
- `PdfDing` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Penpot` (roqueos): needs values generated at install (x-roqueos.gerar)
- `PhotoPrism` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Pihole` (roqueos): needs values generated at install (x-roqueos.gerar)
- `PostgreSQL` (roqueos): needs values generated at install (x-roqueos.gerar)
- `PsiTransfer` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Rallly` (roqueos): needs values generated at install (x-roqueos.gerar)
- `RomM` (roqueos): needs values generated at install (x-roqueos.gerar)
- `SFTPGo` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Seafile` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Siyuan-Note` (roqueos): needs values generated at install (x-roqueos.gerar)
- `SpeedtestTracker` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Sure` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Transmission` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Umami` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Unifi-Network-Application` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Vikunja` (roqueos): needs values generated at install (x-roqueos.gerar)
- `WebDav` (roqueos): needs values generated at install (x-roqueos.gerar)
- `WikiJS` (roqueos): needs values generated at install (x-roqueos.gerar)
- `WireGuardEasy` (roqueos): needs values generated at install (x-roqueos.gerar)
- `Ztnet` (roqueos): needs values generated at install (x-roqueos.gerar)
- `adguard-home` (bigbear): service app declares network_mode and networks
- `ragflow` (icewhale): image quay.io/minio/minio:RELEASE.2025-06-13T11-33-47Z
- `weknora` (icewhale): image minio/minio:RELEASE.2025-09-07T16-13-09Z
- `snappymail` (roqueos): image djmaze/snappymail:v2.38.2
- `big-bear-pihole-unbound` (bigbear): image bigbeartechworld/big-bear-pihole-unbound:2023.11.0
