# PixelOS 17 для POCO F3 (alioth)

Личная сборка [PixelOS](https://pixelos.net) для POCO F3 / Redmi K40 / Mi 11X (alioth).
База — официальный PixelOS один в один; сверху только небольшие наши правки, все собраны
в [OUR_PATCHES.md](OUR_PATCHES.md).

Personal PixelOS 17 build for POCO F3 (alioth): official PixelOS plus a small set of our
own commits, all listed in [OUR_PATCHES.md](OUR_PATCHES.md).

## Как устроено

- Каждый репозиторий с нашими правками — форк upstream под `KimberlyWay`, ветка **`alioth-17`**:
  чистый upstream и сверху только наши коммиты.
- Каждый наш коммит помечен **`[alioth-local]`** и пишет, зачем он и когда его убрать
  (например, «когда PixelOS сделает своё»).
- Каждая выпущенная сборка — тег **`alioth-buildNN`** во всех форках: точное состояние исходников.
- [`local_manifests/alioth.xml`](local_manifests/alioth.xml) подключает все форки к дереву PixelOS.
- Два AOSP-репозитория без зеркала на GitHub — патчами в [`patches/`](patches).

## Сборка

```sh
repo init -u https://github.com/PixelOS-AOSP/android_manifest.git -b seventeen --git-lfs
mkdir -p .repo/local_manifests && cp local_manifests/alioth.xml .repo/local_manifests/
repo sync -c -j8
for p in packages/apps/ImsServiceEntitlement packages/providers/ContactsKeysProvider; do
  git -C $p am $PWD/patches/$(echo $p | tr / _)/*.patch; done
. build/envsetup.sh && breakfast alioth && m pixelos
```

Камерный vendor `vendor/xiaomi/alioth-miuicamera` (проприетарные файлы MIUI-камеры) у автора
закрыт и здесь не публикуется — но его можно приготовить самому: [CAMERA.md](CAMERA.md).

## Обновление с PixelOS

1. `repo sync` подтягивает новый upstream.
2. В каждом форке наши коммиты переносятся поверх нового upstream:
   `git fetch <upstream> seventeen && git rebase --onto FETCH_HEAD <старая база> alioth-17`.
   Конфликт может быть только в наших коммитах — сразу видно, в каком.
3. Если PixelOS сделал то же самое сам — наш коммит удаляется, берём их решение.
4. `GHTOK=<токен> python3 scripts/sync_forks.py --tag alioth-buildNN` заливает ветки, ставит тег
   и обновляет [OUR_PATCHES.md](OUR_PATCHES.md). Скрипт откажется заливать коммит без метки
   `[alioth-local]` или с чужим адресом почты.

## Благодарности

PixelOS, LineageOS, Amiya-project / Tkiliay (device, kernel, vendor), Toyohama (MIUI-камера),
BakaSU / KernelSU, авторы портированных коммитов — указаны в каждом коммите.
