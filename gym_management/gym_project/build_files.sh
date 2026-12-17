#!/bin/bash
set -e

echo "BUILD START"

python manage.py migrate
python manage.py collectstatic --noinput

echo "BUILD END"