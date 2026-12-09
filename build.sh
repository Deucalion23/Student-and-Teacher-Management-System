#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python student_system/manage.py collectstatic --no-input
python student_system/manage.py migrate
