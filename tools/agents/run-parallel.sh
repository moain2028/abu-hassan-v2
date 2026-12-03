#!/usr/bin/env bash
# وكلاء فرعيون متوازون عبر مفتاح بروكسي Genspark (opencode = وكيل برمجة كامل: يقرأ/يكتب/ينفّذ).
#
# الاستخدام:
#   tools/agents/run-parallel.sh [-m model] [-w workdir] [-t seconds] <task1.md> [task2.md ...]
#
#   -m  النموذج الافتراضي (claude-sonnet-5-5). أي ملف مهمة يمكنه تحديد نموذجه بسطر أول:
#         <!-- model: claude-opus-5 -->
#   -w  مجلد العمل. بدونه: كل وكيل في مجلد معزول tools/agents/runs/<stamp>/<task>/work
#       مع -w site : الوكلاء يعدّلون ملفات المشروع الحقيقية — أعطِ كل مهمة ملفات منفصلة.
#   -t  مهلة كل وكيل بالثواني (1200)
#
# نماذج مُختبرة كوكلاء (2026-12-02): claude-opus-5 · claude-sonnet-5-5 · claude-haiku-5-5 ·
#   gpt-6.1-sol · deep-seek-v4.1-flash      (gpt-6.2-sol يفشل داخل opencode — لا تستخدمه)
# كل وكيل له قاعدة بيانات opencode خاصة (XDG_DATA_HOME) — المشتركة تتصادم عند التشغيل المتزامن.
# الحد: 4 وكلاء معاً (4 أنوية / 7.8GB — 4 وكلاء قيسوا عند ذروة ~2GB).
set -uo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"; source "$DIR/env.sh"
MODEL="claude-sonnet-5-5"; WORKDIR=""; TIMEOUT=1200
while getopts "m:w:t:" o; do case $o in
  m) MODEL=$OPTARG;; w) WORKDIR=$(cd "$OPTARG" && pwd);; t) TIMEOUT=$OPTARG;; *) exit 2;; esac; done
shift $((OPTIND-1))
[ $# -eq 0 ] && { sed -n '2,17p' "$0"; exit 2; }
[ $# -gt 4 ] && { echo "الحد الأقصى 4 وكلاء متوازين"; exit 1; }

STAMP=$(date +%Y%m%d-%H%M%S)
for task in "$@"; do
  [ -f "$task" ] || { echo "ملف المهمة غير موجود: $task"; exit 1; }
  task="$(cd "$(dirname "$task")" && pwd)/$(basename "$task")"
  name=$(basename "$task" .md)
  out="$DIR/runs/$STAMP/$name"; mkdir -p "$out/data"
  wd="${WORKDIR:-$out/work}"; mkdir -p "$wd"
  m=$(sed -n '1s/.*model:[[:space:]]*\([^ ]*\).*/\1/p' "$task"); m=${m:-$MODEL}
  (
    cd "$wd" && XDG_DATA_HOME="$out/data" timeout "$TIMEOUT" \
      opencode run -m "gsproxy/$m" "$(cat "$task")" > "$out/log.txt" 2>&1
    echo "[$name] model=$m exit=$?"
  ) &
done
wait
echo "انتهى كل الوكلاء. السجلات: $DIR/runs/$STAMP/*/log.txt"
