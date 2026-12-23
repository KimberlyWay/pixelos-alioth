# Наши правки поверх PixelOS / Our patches on top of PixelOS

Всего: **28** коммитов в **16** репозиториях. Каждый помечен `[alioth-local]` и говорит, когда его убрать. / Every commit is labelled `[alioth-local]` and says when to drop it.

Сгенерировано `scripts/sync_forks.py`, руками не править. / Generated, do not edit.

## `device/xiaomi/alioth`

- Где: [KimberlyWay/android_device_xiaomi_alioth](https://github.com/KimberlyWay/android_device_xiaomi_alioth/commits/alioth-17) (ветка `alioth-17`)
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

- Где: [KimberlyWay/android_device_xiaomi_alioth-miuicamera](https://github.com/KimberlyWay/android_device_xiaomi_alioth-miuicamera/commits/alioth-17) (ветка `alioth-17`)
- Поверх: `Amiya-project/android_device_xiaomi_alioth-miuicamera` ветка `seventeen`, коммит `b1259e5a9834`

- [`8c888b2ac`](https://github.com/KimberlyWay/android_device_xiaomi_alioth-miuicamera/commit/8c888b2acc1fdc064c908a634668c5d7c00e353f) **alioth-miuicamera: Use our camera launcher icons**  
  Camera launcher icon of our choice. Drop to return to the upstream icon.

## `device/xiaomi/sm8250-common`

- Где: [KimberlyWay/android_device_xiaomi_sm8250-common](https://github.com/KimberlyWay/android_device_xiaomi_sm8250-common/commits/alioth-17) (ветка `alioth-17`)
- Поверх: `Amiya-project/android_device_xiaomi_sm8250-common` ветка `seventeen`, коммит `94f947ec4100`

- [`cb70bfc7a`](https://github.com/KimberlyWay/android_device_xiaomi_sm8250-common/commit/cb70bfc7a6afabf0bdfd707eeebcddd812d55a23) **parts: Add local RU translation for device-parts settings (thermal, touch, VPP, display)**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.

## `frameworks/base`

- Где: [KimberlyWay/android_frameworks_base](https://github.com/KimberlyWay/android_frameworks_base/commits/alioth-17) (ветка `alioth-17`)
- Поверх: `PixelOS-AOSP/android_frameworks_base` ветка `seventeen`, коммит `1d1b7f8bdd3b`

- [`599f91a99`](https://github.com/KimberlyWay/android_frameworks_base/commit/599f91a99cc1e5017f769c2febb98200df3ffa5d) **BluetoothMidiService/StatementService/PacProcessor/Proxy/CameraExtensionsProxy: Add local RU translation**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.
- [`eba97f136`](https://github.com/KimberlyWay/android_frameworks_base/commit/eba97f136ec636cbdfd62af710feb0cc43d44e9e) **SystemUI: Add BatteryEventService for Intelligence battery widget** (автор: kleidione Freitas)  
  Our patch on top of PixelOS: ported from other AOSP ROMs to make the Settings Intelligence battery widget update in real time and show Bluetooth devices. Drop this commit and take the PixelOS implementation once upstream ships one. Source: https://github.com/jacksproject/android_frameworks_base
- [`9a0929d75`](https://github.com/KimberlyWay/android_frameworks_base/commit/9a0929d75bada5cfa88fee4e0f981d229a92dce5) **BatteryEventService: Add WakeLock and BATTERY_LEVEL_CHANGED support** (автор: kleidione Freitas)  
  Our patch on top of PixelOS: ported from other AOSP ROMs to make the Settings Intelligence battery widget update in real time and show Bluetooth devices. Drop this commit and take the PixelOS implementation once upstream ships one. Source: https://github.com/jacksproject/android_frameworks_base
- [`eb406c01a`](https://github.com/KimberlyWay/android_frameworks_base/commit/eb406c01a793ed1497fe3682752bd2d4aaa3e2c7) **SystemUI: Show charging power and battery temperature on lock screen**  
  Our feature on top of PixelOS, idea and setting key from crDroid/Evolution X "lockscreen_battery_info", reimplemented with the real battery current. Drop if PixelOS ships an equivalent.

## `kernel/xiaomi/sm8250`

- Где: [KimberlyWay/android_kernel_xiaomi_sm8250](https://github.com/KimberlyWay/android_kernel_xiaomi_sm8250/commits/alioth-17) (ветка `alioth-17`)
- Поверх: `Amiya-project/android_kernel_xiaomi_sm8250` ветка `seventeen`, коммит `cffc64d0d561`

- [`968f95b16`](https://github.com/KimberlyWay/android_kernel_xiaomi_sm8250/commit/968f95b1665b2ede40c980ace6ac5a99f6e500d4) **ARM64: dts: alioth: Add j3ssun 5000mAh battery profile and qcom,j3s-batt-profile (keep K11A 4520mAh profiles)**  
  5000 mAh replacement battery profile. Keep while that battery is installed.
- [`0f4ea25ec`](https://github.com/KimberlyWay/android_kernel_xiaomi_sm8250/commit/0f4ea25ec53cb02abe24eccaac781090c40910ea) **ARM64: dts: alioth: Cap replacement 5000mAh pack at 4.45V (j3ssun profile ceiling/ffc threshold, PD pump limit)**  
  5000 mAh replacement battery limits. Keep while that battery is installed.
- [`2f7b78487`](https://github.com/KimberlyWay/android_kernel_xiaomi_sm8250/commit/2f7b7848739327c5a0db03126035a995c491c84c) **power: supply: Backport johnmart19 cycle accounting safeguards**  
  Battery cycle counter safeguards. Drop if the upstream kernel takes them.
- [`a209cef98`](https://github.com/KimberlyWay/android_kernel_xiaomi_sm8250/commit/a209cef9801564f6e3ba5f8dd8ad2f4f0edf1db2) **kernelsu: Integrate BakaSU with manual hooks, enable CFI**  
  Built-in root (KernelSU/BakaSU, source in KimberlyWay/BakaSU branch alioth-17 at kernel/xiaomi/sm8250/KernelSU) and CFI. Keep while we want built-in root.

## `kernel/xiaomi/sm8250/KernelSU`

- Где: [KimberlyWay/BakaSU](https://github.com/KimberlyWay/BakaSU/commits/alioth-17) (ветка `alioth-17`)
- Поверх: `Baka-SU/BakaSU` ветка `main`, коммит `5785bdb80913`

- [`d965869ed`](https://github.com/KimberlyWay/BakaSU/commit/d965869edfbdc4f5ef4b4eb613a7aecd69bef210) **preinit: Drop return value from void stub (upstream 5d6d1843)**  
  Build fix for our 4.19 kernel, taken from upstream 5d6d1843. Drop when moving to a BakaSU release that contains it.

## `packages/apps/ColumbusService`

- Где: [KimberlyWay/android_packages_apps_ColumbusService](https://github.com/KimberlyWay/android_packages_apps_ColumbusService/commits/alioth-17) (ветка `alioth-17`)
- Поверх: `PixelOS-AOSP/android_packages_apps_ColumbusService` ветка `seventeen`, коммит `ec1c0be9381f`

- [`d84fa9683`](https://github.com/KimberlyWay/android_packages_apps_ColumbusService/commit/d84fa9683610ebdfe057dade396dc0a6d028fdc8) **ColumbusService: Add local RU translation**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.

## `packages/apps/DolbyAtmos`

- Где: [KimberlyWay/android_packages_apps_DolbyAtmos](https://github.com/KimberlyWay/android_packages_apps_DolbyAtmos/commits/alioth-17) (ветка `alioth-17`)
- Поверх: `PixelOS-AOSP/android_packages_apps_DolbyAtmos` ветка `seventeen`, коммит `13bbe61cf3e1`

- [`e4b83f291`](https://github.com/KimberlyWay/android_packages_apps_DolbyAtmos/commit/e4b83f291630e08e1ed874bf0cb7605bcd0199f6) **DolbyAtmos: Add local RU translation**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.

## `packages/apps/Settings`

- Где: [KimberlyWay/android_packages_apps_Settings](https://github.com/KimberlyWay/android_packages_apps_Settings/commits/alioth-17) (ветка `alioth-17`)
- Поверх: `PixelOS-AOSP/android_packages_apps_Settings` ветка `seventeen`, коммит `391118e516d2`

- [`02d390f1a`](https://github.com/KimberlyWay/android_packages_apps_Settings/commit/02d390f1a9cde96d60875697df8867edb1627bf0) **Settings: Add local RU translation for custom_strings.xml**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.
- [`f1d46e34a`](https://github.com/KimberlyWay/android_packages_apps_Settings/commit/f1d46e34a3d11a2cb13e5285bb49f546ffcb220f) **Settings: Make google's battery widget work** (автор: ReallySnow)  
  Our patch on top of PixelOS: ported from other AOSP ROMs to make the Settings Intelligence battery widget update in real time and show Bluetooth devices. Drop this commit and take the PixelOS implementation once upstream ships one. Source: https://github.com/Evolution-X/packages_apps_Settings
- [`5d88bd801`](https://github.com/KimberlyWay/android_packages_apps_Settings/commit/5d88bd801444e11b2c26bddffd45009c0cd79db0) **Settings: Fix battery widget not updating in real time** (автор: kleidione Freitas)  
  Our patch on top of PixelOS: ported from other AOSP ROMs to make the Settings Intelligence battery widget update in real time and show Bluetooth devices. Drop this commit and take the PixelOS implementation once upstream ships one. Source: https://github.com/Evolution-X/packages_apps_Settings
- [`345589002`](https://github.com/KimberlyWay/android_packages_apps_Settings/commit/345589002990aaa490537c32db7cb9ecf74cd222) **Settings: Add lock screen charging details toggle**  
  Our feature on top of PixelOS, pairs with the SystemUI commit "Show charging power and battery temperature on lock screen" in frameworks/base. Drop together with it.

## `packages/modules/Uwb`

- Где: [KimberlyWay/android_packages_modules_Uwb](https://github.com/KimberlyWay/android_packages_modules_Uwb/commits/alioth-17) (ветка `alioth-17`)
- Поверх: `PixelOS-AOSP/android_packages_modules_Uwb` ветка `seventeen`, коммит `980c421e23a8`

- [`51b58f139`](https://github.com/KimberlyWay/android_packages_modules_Uwb/commit/51b58f139a9dba57ce08daf3530433f754fd9851) **ServiceUwbResources: Add local RU translation**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.

## `packages/providers/BookmarkProvider`

- Где: [KimberlyWay/android_packages_providers_BookmarkProvider](https://github.com/KimberlyWay/android_packages_providers_BookmarkProvider/commits/alioth-17) (ветка `alioth-17`)
- Поверх: `LineageOS/android_packages_providers_BookmarkProvider` ветка `lineage-24.0`, коммит `8cfd4be65fb5`

- [`5577d34cf`](https://github.com/KimberlyWay/android_packages_providers_BookmarkProvider/commit/5577d34cf49a44b646e62bd1b48a72d83093a649) **BookmarkProvider: Add local RU translation**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.

## `packages/providers/CallLogProvider`

- Где: [KimberlyWay/android_packages_providers_CallLogProvider](https://github.com/KimberlyWay/android_packages_providers_CallLogProvider/commits/alioth-17) (ветка `alioth-17`)
- Поверх: `LineageOS/android_packages_providers_CallLogProvider` ветка `lineage-24.0`, коммит `1d4534e1a7da`

- [`5aab4e604`](https://github.com/KimberlyWay/android_packages_providers_CallLogProvider/commit/5aab4e604e027607eef04dbcdd96dc16ed08ab49) **CallLogProvider: Add local RU translation**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.

## `packages/services/Telephony`

- Где: [KimberlyWay/android_packages_services_Telephony](https://github.com/KimberlyWay/android_packages_services_Telephony/commits/alioth-17) (ветка `alioth-17`)
- Поверх: `PixelOS-AOSP/android_packages_services_Telephony` ветка `seventeen`, коммит `46affaa4183d`

- [`424b99f17`](https://github.com/KimberlyWay/android_packages_services_Telephony/commit/424b99f176143cc42b635de8f8a25ad8c5cb87d9) **Telephony: Add local RU translation for ECM exit dialogs**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.

## `vendor/xiaomi/alioth`

- Где: [KimberlyWay/proprietary_vendor_xiaomi_alioth](https://github.com/KimberlyWay/proprietary_vendor_xiaomi_alioth/commits/alioth-17) (ветка `alioth-17`)
- Поверх: `Amiya-project/proprietary_vendor_xiaomi_alioth` ветка `seventeen`, коммит `d03b912f1c91`

- [`f91282156`](https://github.com/KimberlyWay/proprietary_vendor_xiaomi_alioth/commit/f9128215643009905211e15cfa6c17d5817a5a15) **alioth: display: module calibration table (FeatureType 14) in all non-HDR QDCM modes + module LTM config (HDR modes and display_id untouched)**  
  Display calibration measured for this panel. Keep while we want it.

## `packages/apps/ImsServiceEntitlement`

- Где: патчи в `patches/packages_apps_ImsServiceEntitlement/`
- Поверх: `AOSP` коммит `fc19d81ab2f3`

- `4a492e81f` **ImsServiceEntitlement: Add local RU translation**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.

## `packages/providers/ContactsKeysProvider`

- Где: патчи в `patches/packages_providers_ContactsKeysProvider/`
- Поверх: `AOSP` коммит `f9df0eba9f0b`

- `3dc62874c` **ContactsKeysProvider: Add local RU translation**  
  Local RU translation (upstream ships none). Drop once PixelOS/Crowdin ships an official one.
