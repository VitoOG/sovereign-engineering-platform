# Portable ARM64 Engineering Workstation

Тип артефакта: PROJECT. Статус зрелости: MIXED (см. Runtime State Matrix). Операционное состояние: ACTIVE ENGINEERING ENVIRONMENT (закрытое устройство, не в этом публичном репозитории). В публичном репозитории присутствует только этот документ; списки пакетов, резервные копии или бинарные файлы сюда не импортировались.

## Область охвата

- ARM64 Linux base.
- Локальная разработка и операции.
- Надзор за сервисами.
- Offline-first workflow.
- Безопасный частный доступ.

## Основание доказательств и ограничения

Для этого класса устройств существуют два уровня доказательств, которые нельзя считать эквивалентными.

1. **FILE-VERIFIED**: реальные audit output-файлы были непосредственно открыты и прочитаны ассистентом (Termux tools_capability_report.txt и network_audit_report.txt, датированные 26 августа 2026 года). Они подтверждают на реальном Android/Termux-устройстве: ADB 1.0.41 работал; Nmap 7.991 выполнил реальное сканирование localhost (100 портов, все закрыты/фильтруются, 0 открытых); OpenSSH 10.5p1 присутствовал; dos2unix, patch, cmatrix, dialog и sudo присутствовали; lsof не обнаружил открытых сетевых сокетов на момент захвата.
2. **SELF-REPORTED (raw transcript)**: был предоставлен отдельный более полный terminal transcript, содержащий список Termux $PREFIX/bin (172 пакета) и вложенную среду proot-distro Debian GNU/Linux 13 (512 пакетов), включая полные списки исполняемых файлов. Это текст команды и вывода, а не файл, найденный и открытый ассистентом в рабочем пространстве. Поэтому это уровень ниже FILE-VERIFIED, но выше обычного повествовательного описания: он содержит явные отрицательные проверки и согласуется с FILE-VERIFIED уровнем выше.

## Подтверждённые отрицательные результаты (по SELF-REPORTED transcript)

Предоставленный transcript содержит проверки наличия/отсутствия, а не только инвентаризационные списки. На момент захвата в обеих средах, Termux и вложенной Debian:

- ps -ef | grep -E 'sshd|nginx|named|suricata|llama|erica|headscale|tailscale|python' не нашёл daemon-процессов (совпала только интерактивная оболочка).
- ss -lntup не вывел прослушивающих TCP/UDP-сокетов.

Это означает: headscale, tailscale/tailscaled, nginx, sshd, named, suricata и локальный inference server на базе llama были установлены/исполняемы, но не работали на этом устройстве в момент захвата. Не описывайте их как активные сервисы устройства.

**Связь PATH между средами — подтверждена transcript, риск пока не оценён:** Termux $PATH был указан как /data/data/com.termux/files/home/go/bin:/data/data/com.termux/files/usr/bin, а проверка внутри вложенной Debian показывала, что /data/data/com.termux/files/usr/bin также присутствует в PATH Debian. Это реальное самоотчётное наблюдение; является ли оно намеренной интеграцией или слабостью изоляции, можно установить только контролируемым тестом.

Для каждого компонента различайте:
- **Installed** — пакет/бинарный файл присутствует.
- **Executable** — бинарный файл запускается.
- **Configured** — файл конфигурации существует.
- **Running** — наблюдался активный процесс.
- **Listening** — наблюдался открытый socket.
- **Tested** — выполнен конкретный тест/вызов.
- **Verified** — независимо подтверждено инспекцией (FILE-VERIFIED) или связанной Evidence-записью.

## Runtime State Matrix (группировка по функциям)

| Группа функций | Примеры инструментов | Установлены | Исполняемы | Running/Listening | Уровень верификации |
|---|---|---|---|---|---|
| Android host + Termux ARM64 userspace | Termux base (172 пакетов), proot-distro | Да | Да | N/A | SELF-REPORTED |
| Android diagnostics | ADB 1.0.41, Nmap 7.991 (localhost scan выполнен), OpenSSH 10.5p1 | Да | Да, scan фактически выполнен | Открытых портов не найдено | FILE-VERIFIED |
| Вложенная Debian | Debian GNU/Linux 13 (trixie), 512 пакетов под PRoot | Да | Да | Только userspace, утверждение о PID 1 не делается | SELF-REPORTED |
| ARM64 native toolchain | clang-21/LLVM, aarch64-linux-android-*, aarch64-linux-gnu-gcc-14, gdb, make, cmake, nasm | Да | Да | N/A | SELF-REPORTED |
| Binary/reverse-engineering toolchain | radare2 family, objdump, readelf, strings | Да | Да | N/A | SELF-REPORTED |
| Network diagnostics | ip, ss, tcpdump, tshark, mtr, dig, nmap | Да | Да | В момент захвата не активны | SELF-REPORTED + FILE-VERIFIED |
| Security/web testing tooling | nuclei, ffuf, httpx, subfinder, sqlmap, hydra | Да | Да | Не запущены | SELF-REPORTED |
| DNS/DNSSEC toolchain | named, dnssec-*, rndc | Да | Да | Не запущены/listening | SELF-REPORTED |
| Web server | nginx | Да | Да | Не запущен/listening | SELF-REPORTED |
| Remote engineering (SSH) | ssh, sshd, ssh-keygen | Да | Да | Не запущены/listening | SELF-REPORTED |
| Sovereign mesh tooling | headscale, tailscale, tailscaled | Да | Да | Не запущены/listening | SELF-REPORTED |
| Local AI на этом устройстве | llama, erica (поиск выполнялся, не найдено) | Наличие не подтверждено | N/A | Не запущен | SELF-REPORTED |
| System/process/namespace tooling | proot, unshare, nsenter, systemd analysis tools | Да | Да | N/A | SELF-REPORTED |
| Android bridge | adb, fastboot, logcat, getprop | Да | Да, adb фактически запускался | Daemon запускался успешно | FILE-VERIFIED |
| File/data engineering | tar, zip, jq, sed, awk, openssl | Да | Да | N/A | SELF-REPORTED |
| Python runtime | Python 3.13/3.14, pip, Flask | Да | Да | N/A | SELF-REPORTED |
| Go security binaries | ffuf, httpx, nuclei, subfinder ($HOME/go/bin) | Да | Да | N/A | SELF-REPORTED |
| Rust toolchain | rustup (/root/.cargo/bin) | Да | Да | N/A | SELF-REPORTED |
| Smart-contract security (Debian) | solc, slither, crytic-compile | Да | Да | N/A | SELF-REPORTED |
| Network security/IDS | suricata и связанные инструменты | Да | Да | Не запущены | SELF-REPORTED |

Маркер [UNRESOLVED_SPEC: Requires Hardware/Code Verification] относится к точным версиям пакетов, benchmark/performance значениям, тепловым пределам и заключению о безопасности PATH-coupling. До заключения требуется прямой тест.

## Воспроизводимость

Public Reproducibility: отсутствует. Ни scripts, конфигурация, ни manifests пакетов этой среды не публиковались в этом репозитории.
