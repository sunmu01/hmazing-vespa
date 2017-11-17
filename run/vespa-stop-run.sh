#!/bin/bash
# Copyright 2017 Yahoo Holdings. Licensed under the terms of the Apache 2.0 license. See LICENSE in the project root.
set -e

if [ $# -ne 0 ]; then
  echo "Usage: $0"
  echo "You should on root user now."
  exit 1
fi

DIR=$(cd $(dirname "${BASH_SOURCE[0]}") && pwd)
cd $DIR

# Workaround until we figure out why rpm does not set the ownership.
chown -R vespa:vespa /opt/vespa

export VESPA_CONFIG_SERVERS=$(hostname)

/opt/vespa/bin/vespa-stop-services
# Give vespa some time to come up before stoping vespa
sleep 5
/opt/vespa/bin/vespa-stop-configserver
