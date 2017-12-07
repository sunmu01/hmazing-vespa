#!/bin/bash
output=`python category.py > category.json`
sudo cp category.json /www/html/trees/category.json