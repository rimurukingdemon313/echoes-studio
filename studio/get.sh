#!/bin/bash
# bash studio/get.sh ffmpeg [more packages]: install Debian packages on a build machine without ever hanging. On 27 and 28 December the machine's own
# mirror stopped answering, so every try has a time limit, and after the first one Ubuntu's main server is asked instead.
# bash studio/get.sh decoder: only the ffmpeg program, from PyPI in seconds, without apt. There is no ffprobe in it.
if [ "$1" = decoder ]; then
  for try in 1 2 3; do timeout 60 pip install -q imageio-ffmpeg && sudo ln -sf "$(python3 -c "import imageio_ffmpeg as i; print(i.get_ffmpeg_exe())")" /usr/local/bin/ffmpeg && ffmpeg -version >/dev/null && exit 0; done
  set -- ffmpeg
fi
for try in 1 2 3 4 5; do
  sudo timeout -k 5 45 apt-get -o Acquire::http::Timeout=10 -o Acquire::Retries=1 update -qq >/dev/null 2>&1
  sudo timeout -k 5 100 apt-get -o Acquire::http::Timeout=10 -o Acquire::Retries=1 -o DPkg::Lock::Timeout=30 install -y -qq "$@" >/dev/null 2>&1 && exit 0
  echo "try $try to install $* did not work"; sudo dpkg --configure -a >/dev/null 2>&1
  [ -e /etc/apt/apt-mirrors.txt ] && echo "http://archive.ubuntu.com/ubuntu/" | sudo tee /etc/apt/apt-mirrors.txt >/dev/null
  sudo sed -i 's#http://azure.archive.ubuntu.com#http://archive.ubuntu.com#g' /etc/apt/sources.list /etc/apt/sources.list.d/* 2>/dev/null; sleep 3
done
exit 1
