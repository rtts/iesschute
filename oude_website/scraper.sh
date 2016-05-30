#!/bin/sh

wget \
    --recursive \
    --page-requisites \
    --html-extension \
    --convert-links \
    --restrict-file-names=windows \
    --domains www.iesschute.nl \
    http://www.iesschute.nl/
