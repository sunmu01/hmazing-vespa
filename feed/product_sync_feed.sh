#!/bin/bash
output=`python ./product_sync.py > ./product.json`
vespa-feeder ./product.json -v