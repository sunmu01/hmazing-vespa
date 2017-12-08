#!/bin/bash
output=`python category_sync.py > category.json`
sudo cp category.json /www/html/trees/category.json