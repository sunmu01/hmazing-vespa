#!/bin/bash
output=`python ./collection_sync.py > ./collection.json`
vespa-feeder ./collection.json -v