#!/bin/bash
output=`python ./vendor_sync.py > ./vendor.json`
vespa-feeder ./vendor.json -v