# Наши правки поверх PixelOS / Our patches on top of PixelOS

Всего: **30** коммитов в **15** репозиториях. Каждый помечен `[alioth-local]` и говорит, когда его убрать. / Every commit is labelled `[alioth-local]` and says when to drop it.

Сгенерировано `scripts/sync_forks.py`, руками не править. / Generated, do not edit.

## `device/xiaomi/alioth`

- Где: [KimberlyWay/android_device_xiaomi_alioth](https://github.com/KimberlyWay/android_device_xiaomi_alioth/commits/alioth-17-qpr2) (ветка `alioth-17-qpr2`)
- Поверх: `Amiya-project/android_device_xiaomi_alioth` ветка `seventeen`, коммит `aa7cca0516c9`

- [`6ca1b194c`](https://github.com/KimberlyWay/android_device_xiaomi_alioth/commit/6ca1b194cd783ea07e7227b580cdee05aad08760) **alioth: power_profile: battery.capacity 4520 -> 5000 (5000mAh battery)**  
  5000 mAh replacement battery. Keep while that battery is installed.
- [`9565dfc26`](https://github.com/KimberlyWay/android_device_xiaomi_alioth/commit/9565dfc266bf839fe5790241ec1db63bf9195678) **alioth: enable own Updater with placeholder URLs (updates.invalid, not the official PixelOS server)**  
  Own OTA updater. Keep while we publish our own builds.
- [`7d8b60973`](https://github.com/KimberlyWay/android_device_xiaomi_alioth/commit/7d8b609735650873a50f5c805853ca41123b8a3b) **alioth: Updater: own OTA feed on Cloudflare R2 (ota.mywisp.uk)**  
  Own OTA updater feed. Keep while we publish our own builds.
- [`7e6df68df`](https://github.com/KimberlyWay/android_device_xiaomi_alioth/commit/7e6df68dfe803b9a88a960cf895615f073b78ddc) **alioth: Retain color service lookup for calibrated display modes**  
  Display calibration support. Drop if the device tree upstream ships the same fix.

## `device/xiaomi/alioth-miuicamera`

- Где: [KimberlyWay/android_device_xiaomi_alioth-miuicamera](https://github.com/KimberlyWay/android_device_xiaomi_alioth-miuicamera/commits/alioth-17-qpr2) (ветка `alioth-17-qpr2`)
- Поверх: `Amiya-project/android_device_xiaomi_alioth-miuicamera` ветка `seventeen`, коммит `b1259e5a9834`

- [`8c888b2ac`](https://github.com/KimberlyWay/android_device_xiaomi_alioth-miuicamera/commit/8c888b2acc1fdc064c908a634668c5d7c00e353f) **alioth-miuicamera: Use our camera launcher icons**  
  Camera launcher icon of our choice. Drop to return to the upstream icon.

## `device/xiaomi/sm8250-common`

- Где: [KimberlyWay/android_device_xiaomi_sm8250-common](https://github.com/KimberlyWay/android_device_xiaomi_sm8250-common/commits/alioth-17-qpr2) (ветка `alioth-17-qpr2`)
- Поверх: `Amiya-project/android_device_xiaomi_sm8250-common` ветка `seventeen`, коммит `94f947ec4100`

- [`cb70bfc7a`](https://github.com/KimberlyWay/android_device_xiaomi_sm8250-common/commit/cb70bfc7a6afabf0bdfd707eeebcddd812d55a23) **parts: Add local RU translation for device-parts settings (thermal, touch, VPP, display)**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.
- [`ee8d302cb`](https://github.com/KimberlyWay/android_device_xiaomi_sm8250-common/commit/ee8d302cb5564e0c0c41c20e45b3d38529377e2a) **sm8250-common: Report 5.15 to the BPF loader**  
  QPR2 boot fix. Drop when the device tree upstream raises the version itself.

## `frameworks/base`

- Где: [KimberlyWay/android_frameworks_base](https://github.com/KimberlyWay/android_frameworks_base/commits/alioth-17-qpr2) (ветка `alioth-17-qpr2`)
- Поверх: `PixelOS-AOSP/android_frameworks_base` ветка `seventeen-qpr2`, коммит `ec8f3f4e679e`

- [`e09075dbe`](https://github.com/KimberlyWay/android_frameworks_base/commit/e09075dbe01c39ae0bf0ba69fbbfd3e0c66be805) **BluetoothMidiService/StatementService/PacProcessor/Proxy/CameraExtensionsProxy: Add local RU translation**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.
- [`7a7e46d38`](https://github.com/KimberlyWay/android_frameworks_base/commit/7a7e46d389dc513adc2ba4ddf75e68cfb883a232) **SystemUI: Add BatteryEventService for Intelligence battery widget** (автор: kleidione Freitas)  
  Our patch on top of PixelOS: ported from other AOSP ROMs to make the Settings Intelligence battery widget update in real time and show Bluetooth devices. Drop this commit and take the PixelOS implementation once upstream ships one. Source: https://github.com/jacksproject/android_frameworks_base
- [`7a1f9cc0a`](https://github.com/KimberlyWay/android_frameworks_base/commit/7a1f9cc0aed3d1a49b94be4030b91a0c53d4327b) **BatteryEventService: Add WakeLock and BATTERY_LEVEL_CHANGED support** (автор: kleidione Freitas)  
  Our patch on top of PixelOS: ported from other AOSP ROMs to make the Settings Intelligence battery widget update in real time and show Bluetooth devices. Drop this commit and take the PixelOS implementation once upstream ships one. Source: https://github.com/jacksproject/android_frameworks_base
- [`2eb1d9253`](https://github.com/KimberlyWay/android_frameworks_base/commit/2eb1d9253c2a5a0e9c7bea18c97dfd7365a0c254) **SystemUI: Show charging power and battery temperature on lock screen**  
  Our feature on top of PixelOS, idea and setting key from crDroid/Evolution X "lockscreen_battery_info", reimplemented with the real battery current. Drop if PixelOS ships an equivalent.

## `kernel/xiaomi/sm8250`

- Где: [KimberlyWay/android_kernel_xiaomi_sm8250](https://github.com/KimberlyWay/android_kernel_xiaomi_sm8250/commits/alioth-17-qpr2) (ветка `alioth-17-qpr2`)
- Поверх: `Amiya-project/android_kernel_xiaomi_sm8250` ветка `seventeen`, коммит `cffc64d0d561`

- [`968f95b16`](https://github.com/KimberlyWay/android_kernel_xiaomi_sm8250/commit/968f95b1665b2ede40c980ace6ac5a99f6e500d4) **ARM64: dts: alioth: Add j3ssun 5000mAh battery profile and qcom,j3s-batt-profile (keep K11A 4520mAh profiles)**  
  5000 mAh replacement battery profile. Keep while that battery is installed.
- [`0f4ea25ec`](https://github.com/KimberlyWay/android_kernel_xiaomi_sm8250/commit/0f4ea25ec53cb02abe24eccaac781090c40910ea) **ARM64: dts: alioth: Cap replacement 5000mAh pack at 4.45V (j3ssun profile ceiling/ffc threshold, PD pump limit)**  
  5000 mAh replacement battery limits. Keep while that battery is installed.
- [`2f7b78487`](https://github.com/KimberlyWay/android_kernel_xiaomi_sm8250/commit/2f7b7848739327c5a0db03126035a995c491c84c) **power: supply: Backport johnmart19 cycle accounting safeguards**  
  Battery cycle counter safeguards. Drop if the upstream kernel takes them.
- [`a209cef98`](https://github.com/KimberlyWay/android_kernel_xiaomi_sm8250/commit/a209cef9801564f6e3ba5f8dd8ad2f4f0edf1db2) **kernelsu: Integrate BakaSU with manual hooks, enable CFI**  
  Built-in root (KernelSU/BakaSU, source in KimberlyWay/BakaSU branch alioth-17 at kernel/xiaomi/sm8250/KernelSU) and CFI. Keep while we want built-in root.
- [`5fc47b05f`](https://github.com/KimberlyWay/android_kernel_xiaomi_sm8250/commit/5fc47b05f3831f849a42f16adbcec0fe751c0785) **bpf: Allow bpf_get_netns_cookie in SOCK_OPS and CGROUP_SOCKOPT**  
  5.15 BPF features for Android 17 QPR2. Drop when the upstream kernel tree gets the same backports.
- [`b00a1fea1`](https://github.com/KimberlyWay/android_kernel_xiaomi_sm8250/commit/b00a1fea194617001629663bb2baab8dcd1f0328) **BACKPORT: binder: frozen notification**  
  Tested in QEMU with KASAN: protocol, dead target and a freeze/unfreeze stress test.

## `kernel/xiaomi/sm8250/KernelSU`

- Где: [KimberlyWay/BakaSU](https://github.com/KimberlyWay/BakaSU/commits/alioth-17-qpr2) (ветка `alioth-17-qpr2`)
- Поверх: `Baka-SU/BakaSU` ветка `main`, коммит `5785bdb80913`

- [`d965869ed`](https://github.com/KimberlyWay/BakaSU/commit/d965869edfbdc4f5ef4b4eb613a7aecd69bef210) **preinit: Drop return value from void stub (upstream 5d6d1843)**  
  Build fix for our 4.19 kernel, taken from upstream 5d6d1843. Drop when moving to a BakaSU release that contains it.

## `packages/apps/ColumbusService`

- Где: [KimberlyWay/android_packages_apps_ColumbusService](https://github.com/KimberlyWay/android_packages_apps_ColumbusService/commits/alioth-17-qpr2) (ветка `alioth-17-qpr2`)
- Поверх: `PixelOS-AOSP/android_packages_apps_ColumbusService` ветка `seventeen-qpr2`, коммит `ee874cfcd58f`

- [`c18aabe33`](https://github.com/KimberlyWay/android_packages_apps_ColumbusService/commit/c18aabe33581900c92ea75e1cb47e0119049efea) **ColumbusService: Add local RU translation**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.

## `packages/apps/DolbyAtmos`

- Где: [KimberlyWay/android_packages_apps_DolbyAtmos](https://github.com/KimberlyWay/android_packages_apps_DolbyAtmos/commits/alioth-17-qpr2) (ветка `alioth-17-qpr2`)
- Поверх: `PixelOS-AOSP/android_packages_apps_DolbyAtmos` ветка `seventeen-qpr2`, коммит `cb766d3688ed`

- [`5f0179137`](https://github.com/KimberlyWay/android_packages_apps_DolbyAtmos/commit/5f01791370eee6a3749541b42d329d9238a77658) **DolbyAtmos: Add local RU translation**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.

## `packages/apps/Settings`

- Где: [KimberlyWay/android_packages_apps_Settings](https://github.com/KimberlyWay/android_packages_apps_Settings/commits/alioth-17-qpr2) (ветка `alioth-17-qpr2`)
- Поверх: `PixelOS-AOSP/android_packages_apps_Settings` ветка `seventeen-qpr2`, коммит `b803b39482ca`

- [`1f0c47123`](https://github.com/KimberlyWay/android_packages_apps_Settings/commit/1f0c471235b864b7bd9249d33879785a1a0ac3d0) **Settings: Add local RU translation for custom_strings.xml**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.
- [`e7bbe5760`](https://github.com/KimberlyWay/android_packages_apps_Settings/commit/e7bbe5760e1380967ac105e33612b96b5f36e6c3) **Settings: Make google's battery widget work** (автор: ReallySnow)  
  Our patch on top of PixelOS: ported from other AOSP ROMs to make the Settings Intelligence battery widget update in real time and show Bluetooth devices. Drop this commit and take the PixelOS implementation once upstream ships one. Source: https://github.com/Evolution-X/packages_apps_Settings
- [`a3e328fd7`](https://github.com/KimberlyWay/android_packages_apps_Settings/commit/a3e328fd798e9c77bff728230dcbe7fd18f5d3ef) **Settings: Fix battery widget not updating in real time** (автор: kleidione Freitas)  
  Our patch on top of PixelOS: ported from other AOSP ROMs to make the Settings Intelligence battery widget update in real time and show Bluetooth devices. Drop this commit and take the PixelOS implementation once upstream ships one. Source: https://github.com/Evolution-X/packages_apps_Settings
- [`80d8a69ec`](https://github.com/KimberlyWay/android_packages_apps_Settings/commit/80d8a69ec4caf08336f5f1b3c86bee9f9d9361dc) **Settings: Add lock screen charging details toggle**  
  Our feature on top of PixelOS, pairs with the SystemUI commit "Show charging power and battery temperature on lock screen" in frameworks/base. Drop together with it.

## `packages/modules/Uwb`

- Где: [KimberlyWay/android_packages_modules_Uwb](https://github.com/KimberlyWay/android_packages_modules_Uwb/commits/alioth-17-qpr2) (ветка `alioth-17-qpr2`)
- Поверх: `AOSP` коммит `3a857c27a5ba`

- [`85f979111`](https://github.com/KimberlyWay/android_packages_modules_Uwb/commit/85f9791113241c997528961633ae904bd67a6bf6) **ServiceUwbResources: Add local RU translation**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.

## `packages/providers/BookmarkProvider`

- Где: [KimberlyWay/android_packages_providers_BookmarkProvider](https://github.com/KimberlyWay/android_packages_providers_BookmarkProvider/commits/alioth-17-qpr2) (ветка `alioth-17-qpr2`)
- Поверх: `LineageOS/android_packages_providers_BookmarkProvider` ветка `lineage-24.0`, коммит `8cfd4be65fb5`

- [`983ee9929`](https://github.com/KimberlyWay/android_packages_providers_BookmarkProvider/commit/983ee9929832e8128b798022a89ebca8e66b10e4) **BookmarkProvider: Add local RU translation**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.

## `packages/providers/CallLogProvider`

- Где: [KimberlyWay/android_packages_providers_CallLogProvider](https://github.com/KimberlyWay/android_packages_providers_CallLogProvider/commits/alioth-17-qpr2) (ветка `alioth-17-qpr2`)
- Поверх: `LineageOS/android_packages_providers_CallLogProvider` ветка `lineage-24.0`, коммит `bb6383ac1908`

- [`26b99ef5f`](https://github.com/KimberlyWay/android_packages_providers_CallLogProvider/commit/26b99ef5f5bf41bef8871823e9377252ad85ecbc) **CallLogProvider: Add local RU translation**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.

## `vendor/xiaomi/alioth`

- Где: [KimberlyWay/proprietary_vendor_xiaomi_alioth](https://github.com/KimberlyWay/proprietary_vendor_xiaomi_alioth/commits/alioth-17-qpr2) (ветка `alioth-17-qpr2`)
- Поверх: `Amiya-project/proprietary_vendor_xiaomi_alioth` ветка `seventeen-qpr2`, коммит `6e342f306bfb`

- [`116b89508`](https://github.com/KimberlyWay/proprietary_vendor_xiaomi_alioth/commit/116b895083d5702f006deea64a4cc5ffc530ab44) **alioth: display: module calibration table (FeatureType 14) in all non-HDR QDCM modes + module LTM config (HDR modes and display_id untouched)**  
  Display calibration measured for this panel. Keep while we want it.

## `packages/apps/ImsServiceEntitlement`

- Где: патчи в `patches-qpr2/packages_apps_ImsServiceEntitlement/`
- Поверх: `AOSP` коммит `a21851c6cf80`

- `e48b104ad` **ImsServiceEntitlement: Add local RU translation**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.

## `packages/providers/ContactsKeysProvider`

- Где: патчи в `patches-qpr2/packages_providers_ContactsKeysProvider/`
- Поверх: `AOSP` коммит `f9df0eba9f0b`

- `26bbd20c1` **ContactsKeysProvider: Add local RU translation**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.
