# Как приготовить камеру (MIUI Camera для alioth)

Камера в сборке — это MIUI-камера, которую Toyohama (Amiya-project / Tkiliay) вытаскивает
из стоковой прошивки Xiaomi. Готовый vendor с её файлами (`vendor/xiaomi/alioth-miuicamera`)
у автора закрыт и здесь не публикуется, но рецепт открыт: его можно приготовить самому.

Рецепт лежит в [`device/xiaomi/alioth-miuicamera`](https://github.com/KimberlyWay/android_device_xiaomi_alioth-miuicamera/tree/alioth-17)
(форк [Amiya-project](https://github.com/Amiya-project/android_device_xiaomi_alioth-miuicamera)):

| Файл | Что делает |
|---|---|
| `proprietary-files.txt` | какие файлы взять из прошивки и куда положить |
| `extract-files.py` | достаёт их и чинит (см. ниже) |
| `patches/` | 4 патча apktool для самой `MiuiCamera.apk` |
| `shims/` | `libgui_shim_miuicamera` — прослойка для библиотек камеры |
| `configs/`, `sepolicy/`, `rro_overlay/` | разрешения, SELinux, оверлей (иконка и т. п.) |

## Откуда берётся

Прошивка-донор указана в первой строке `proprietary-files.txt`:
**alioth MIUI 14 `V816.0.10.0.TKHCNXM`** (китайская, Android 13, `RKQ1.211001.001`).
Это не HyperOS — берётся именно эта версия.

Что вытаскивается:

- `MiuiCamera.apk` (из `product/priv-app`) — сама камера;
- `libcamera_algoup_jni.xiaomi.so`, `libcamera_mianode_jni.xiaomi.so`, `libmicampostproc_client.so`,
  `vendor.xiaomi.hardware.campostproc@1.0.so` (из `system/lib64`) — её нативные библиотеки;
- `vendor/camera/mimoji/*`, `vendor/camera/model/model_front.dlc`, `vendor/camera/fonts/*` — Mimoji,
  модели и шрифты водяных знаков;
- `MiuiExtraPhoto.apk` и `gson.jar` — редактор/доп. эффекты фото.

Что `extract-files.py` с ними делает:

- в `libcamera_algoup_jni` и `libcamera_mianode_jni` добавляет зависимость на
  `libgui_shim_miuicamera.so`, в первой ещё правит байты `08 AD 40 F9 -> 08 A9 40 F9`
  (смещение поля в новом libgui);
- из `libmicampostproc_client` убирает зависимость на `libhidltransport.so` (его больше нет);
- `vendor.xiaomi.hardware.campostproc@1.0` переименовывает с суффиксом `_system`;
- к `MiuiCamera.apk` через apktool применяет патчи из `patches/`:
  1. запуск камеры с экрана блокировки;
  2. галерея открывается отдельной задачей;
  3. камера не перехватывает управление яркостью;
  4. пропуск диалога «Центра безопасности» (CTA) при первом запуске.

## Как приготовить

Нужно дерево PixelOS (см. [README](README.md)) и `java` для apktool.

1. Скачать полную OTA-прошивку **alioth `V816.0.10.0.TKHCNXM`** (recovery/OTA zip с `payload.bin`;
   ищется по номеру версии на зеркалах прошивок Xiaomi).
2. Из корня дерева:

   ```sh
   cd device/xiaomi/alioth-miuicamera
   ./extract-files.py /путь/к/miui_ALIOTH...V816.0.10.0.TKHCNXM...zip
   ```

   Скрипт сам распакует `payload.bin`, вытащит файлы по списку, применит исправления и патчи
   и создаст `vendor/xiaomi/alioth-miuicamera` с готовыми makefile.
3. Собрать как обычно (`m pixelos`).

Другая версия прошивки — на свой риск: исправления байтов и патчи apktool рассчитаны именно на
файлы из `V816.0.10.0.TKHCNXM`.

## Наша копия

Готовый vendor, с которым собирались наши сборки, лежит в приватной резервной копии
(GitLab, ветка `seventeen`, коммит `ead4470`, 19 файлов, крупные — через Git LFS).
