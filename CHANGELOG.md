# Changelog — S23 Ultra Tweaks (One UI 8.5 Port)

Este histórico registra exclusivamente as versões deste port para **One UI 8.5 / Android 16 (`SM-S918B`, `S918BXXSAFZH3`, kernel `5.15.189`)**. A numeração de versão acompanha o projeto original [`dtechterminal/s23-ultra-tweaks`](https://github.com/dtechterminal/s23-ultra-tweaks) para referência direta.

## v1.8.18

Primeiro lançamento completo e validado em aparelho real (`SM-S918B` `S918BXXSAFZH3` ZTO) para One UI 8.5 / Android 16, incorporando as melhorias da `v1.8.18` do upstream:

### Adaptações específicas da One UI 8.5
- **Kernel `5.15.189` (AirDrop & Wi-Fi 7):**
  - `kiwi_v2.ko`, `wonder.ko`, `mhifix.ko` e `bwfix.ko` compilados contra a árvore `5.15.189-android13-8-33413713-abS918BXXSAFZH3` com `Module.symvers` extraído dos 367 módulos stock de `vendor_dlkm.img` (0 CRC mismatches).
  - Adicionado `CNSS_SYS_REBOOT=7` em `s23_cnss_compat.h` e `CONFIG_WLAN_TX_MON_2_0=y` em `build-kiwi.sh` (eliminando 19 símbolos indefinidos de monitor/LPC).
  - Adaptado `wonder.ko` para o `mac80211` do kernel 5.15 (`is_valid_ack_signal`, `HAS_RATE_CONTROL`, `wonder_set_rts_threshold`, `kstrtobool`).
- **Patches de APK/JAR para Android 16:**
  - `hideksupatch.sh`: suporte a diretivas `.line` no smali da One UI 8.5 + dex alinhado (`zipalign`) e compilação `odex`/`vdex` no aparelho (`hideksu-ed158a94-3.tar.gz`).
  - `chargewatts` (`noticehook.py` + `build.sh`): adaptado para `ChargingNotification.getContentText()` do `SystemUI.apk` da 8.5 e `AODService.apk`.
  - `cam24patch.py`: suporte a `CameraResolutionMap.initializeBackVideoResolutionMapMap()` e `ProVideoZoomController.isSecondTeleLensSupported()` (24 fps no Vídeo padrão + 10x em 25/48/50 fps no Vídeo Pro).
  - `nhpatch.py`: correção de off-by-one para `SecNotificationIntelligenceController.getAvailabilityStatus()` em `SecSettings.apk` (incluindo patch combinado com `colortone`).
- **Payloads nativos Android 16:**
  - `colortone`, `audioeraser`, `galaxyai` e `settingssearch` extraídos de `SM-S928B` `S928BXXS6DZH2` (One UI 8.5 / Android 16).
- **Canal de atualização isolado:**
  - `updateJson`, `module/update.json` e `PAYLOAD_URL` apontados exclusivamente para `mrazrmx/s23-ultra-tweaks-oneui85`, impedindo atualizações acidentais com builds da One UI 9.0.

### Melhorias herdadas da `v1.8.18` do upstream
- `hideksu` com `services.odex`/`services.vdex` compilados no aparelho (elimina engasgos do `system_server`) e visibilidade para `com.google.android.packageinstaller`.
- Correção de binds empilhados sob `/data/adb` ao combinar `colortone` + `highlights` ou atualizar sem reboot.
- **Quick apply** (pula checagens lentas de tweaks inalterados no mesmo boot) e correção de pendências na WebUI.
