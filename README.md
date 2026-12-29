<p><picture>
  <source media="(max-width: 600px)" srcset="docs/banner-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/banner-dark.svg">
  <img src="docs/banner-light.svg" width="100%" alt="PixelOS 17 для POCO F3 (alioth)">
</picture></p>

# PixelOS 17 для POCO F3 (alioth)

Личная сборка [PixelOS](https://pixelos.net) для POCO F3 / Redmi K40 / Mi 11X (alioth).
База — официальный PixelOS один в один; сверху только небольшие наши правки, все собраны
в [OUR_PATCHES.md](OUR_PATCHES.md).

Personal PixelOS 17 build for POCO F3 (alioth): official PixelOS plus a small set of our
own commits, all listed in [OUR_PATCHES.md](OUR_PATCHES.md).

## Две ветки

| Android | Ветка в форках | Манифест PixelOS | Наш манифест | Список правок |
|---|---|---|---|---|
| 17.0 (build 22) | `alioth-17` | `seventeen` | [`local_manifests/`](local_manifests/alioth.xml) | [OUR_PATCHES.md](OUR_PATCHES.md) |
| 17.2, QPR2 (build 27) | `alioth-17-qpr2` | `seventeen-qpr2` | [`local_manifests-qpr2/`](local_manifests-qpr2/alioth.xml) | [OUR_PATCHES_QPR2.md](OUR_PATCHES_QPR2.md) |

Официальной QPR2 для alioth пока нет: device, common и kernel взяты из ветки 17.0.

**17.2 на ядре 4.19.** QPR2 требует от ядра того, чего в 4.19 нет. Без этих трёх коммитов телефон уходит в бутлуп:

- `kernel/xiaomi/sm8250`: `bpf_get_netns_cookie` для SOCK_OPS и CGROUP_SOCKOPT;
- `device/xiaomi/sm8250-common`: `ro.bpf.kver_override=5.15.189` (работает только вместе с предыдущим);
- `kernel/xiaomi/sm8250`: бэкпорт «binder: frozen notification» из android12-5.10.

> [!WARNING]
> Тег `alioth-build23` этих коммитов не содержит и **не загружается**. Берите `alioth-build26` или новее.
> Build 25 загрузилась на телефоне 25.12.2026, но в ней падала MIUI-камера; в build 26 это исправлено.

## Как устроено

<p><picture>
  <source media="(max-width: 600px)" srcset="docs/steps-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/steps-dark.svg">
  <img src="docs/steps-light.svg" width="100%" alt="Чистый PixelOS, сверху коммиты [alioth-local], затем тег сборки alioth-buildNN">
</picture></p>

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

Для QPR2 то же самое, но `-b seventeen-qpr2`, `local_manifests-qpr2/alioth.xml` и `patches-qpr2/`.
Анализу исходников QPR2 на ПК с 32 ГБ памяти не хватает даже 32 ГБ подкачки; помогает
`export SOONG_INCREMENTAL_ANALYSIS=false GOMEMLIMIT=26GiB SOONG_NINJA=ninja`.

## Обновление с PixelOS

1. `repo sync` подтягивает новый upstream.
2. В каждом форке наши коммиты переносятся поверх нового upstream:
   `git fetch <upstream> seventeen && git rebase --onto FETCH_HEAD <старая база> alioth-17`.
   Конфликт может быть только в наших коммитах — сразу видно, в каком.
3. Если PixelOS сделал то же самое сам — наш коммит удаляется, берём их решение.
4. `GHTOK=<токен> python3 scripts/sync_forks.py [--qpr2] --tag alioth-buildNN` заливает ветки, ставит тег
   и обновляет [OUR_PATCHES.md](OUR_PATCHES.md). Скрипт откажется заливать коммит без метки
   `[alioth-local]` или с чужим адресом почты.

## Благодарности

PixelOS, LineageOS, Amiya-project / Tkiliay (device, kernel, vendor), Toyohama (MIUI-камера),
BakaSU / KernelSU, авторы портированных коммитов — указаны в каждом коммите.
