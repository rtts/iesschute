#!/bin/bash

# A little magic that kills children
trap "trap - SIGTERM && kill -- -$$" SIGINT SIGTERM EXIT

(cd project/static && sass --scss --watch main.scss:main.css) &
/usr/bin/livereload &
./manage.py runserver
