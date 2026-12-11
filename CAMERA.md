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

Прошивка-донор указана в первой строке `proprietary-files.txt`: **`V816.0.10.0.TKHCNXM`**.
Это **HyperOS 1.0.10** для alioth, китайская (`OS1.0.10.0.TKHCNXM`, Android 13): номер `V816…`
HyperOS 1.0 пишет внутри прошивки, а в названии файла и в настройках он выглядит как `OS1.0.10.0`.

Проверенный файл прошивки: 4 091 845 970 байт, MD5 `ddf5cf5ea06047967b6716aad242ab7d`.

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

1. Скачать полную OTA-прошивку **alioth HyperOS `OS1.0.10.0.TKHCNXM`** (recovery/OTA zip с `payload.bin`;
   ищется по номеру версии на зеркалах прошивок Xiaomi) и сверить MD5 с указанным выше.
2. Из корня дерева:

   ```sh
   cd device/xiaomi/alioth-miuicamera
   ./extract-files.py /путь/к/прошивке-OS1.0.10.0.TKHCNXM.zip
   ```

   Скрипт сам распакует `payload.bin`, вытащит файлы по списку, применит исправления и патчи
   и создаст `vendor/xiaomi/alioth-miuicamera` с готовыми makefile.
3. Собрать как обычно (`m pixelos`).

Другая версия прошивки — на свой риск: исправления байтов и патчи apktool рассчитаны именно на
файлы из `OS1.0.10.0.TKHCNXM`.

В пути к прошивке не должно быть пробелов: на них спотыкается распаковка образов.

## Проверено

03.11.2026 мы сами приготовили камеру по этому рецепту из указанной прошивки и сравнили с
vendor автора: **13 из 14 файлов совпали байт в байт** (включая исправленные библиотеки, Mimoji,
шрифты, MiuiExtraPhoto). Отличается только `MiuiCamera.apk` — apktool при каждой пересборке
даёт немного другой архив; версия камеры та же, `4.5.003090.0`.

## Наша копия

Готовый vendor, с которым собирались наши сборки, лежит в приватной резервной копии
(GitLab, ветка `seventeen`, коммит `ead4470`, 19 файлов, крупные — через Git LFS).
