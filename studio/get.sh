#!/bin/bash
# bash studio/get.sh ffmpeg [more packages]: install Debian packages on a build machine without ever hanging. On 27 December a mirror stopped answering
# and one piece of a short waited ten minutes for nothing, so every try has a time limit.
for try in 1 2 3 4 5; do
  sudo timeout -k 5 75 apt-get -o Acquire::http::Timeout=15 -o Acquire::Retries=2 update -qq >/dev/null 2>&1
  sudo timeout -k 5 150 apt-get -o Acquire::http::Timeout=15 -o DPkg::Lock::Timeout=30 install -y -qq "$@" >/dev/null 2>&1 && exit 0
  echo "try $try to install $* did not work"; sudo dpkg --configure -a >/dev/null 2>&1; sleep 5
done
exit 1
