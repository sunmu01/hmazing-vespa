#!/bin/bash
echo -e "Tips: If you left the input, that means you choosed default.\n"

echo -e "Choose what you want to do:\n"

echo -e "[1] Creates a new session with the application package that is included in the request. \n    <POST /application/v2/tenant/[tenant name]/session>"
echo -e "[2] Writes the content to the given path, or creates a directory if the path ends with '/'. \n    <PUT /application/v2/tenant/[tenant name]/session/[session id]/content/[path]>"
echo -e "[3] Returns the content of the file at this path, or lists files and directories if path ends with '/'. \n    <GET /application/v2/tenant/[tenant name]/session/[session id]/content/[path]>"
echo -e "[4] Deletes the resource at the given path. \n    <DELETE /application/v2/tenant/[tenant name]/session/[session id]/content/[path]>"
echo -e "[5] Prepares an application with the session id given. \n    <PUT /application/v2/tenant/[tenant name]/session/[session id]/prepared>"
echo -e "[6] Returns the state of a prepared session. The response is the same as a successful prepare operation (above), \n    however the configChangeActions element will be empty. \n    <GET /application/v2/tenant/[tenant name]/session/[session id]/prepared>"
echo -e "[7] Activates an application with the session id given. The session id must be for a prepared session. \n    The operation will make sure the session is activated on all config servers, if more than one is configured. \n    <PUT /application/v2/tenant/[tenant name]/session/[session id]/active>"
echo -e "[8] Returns a list of the currently active applications for the given tenant. \n    <GET /application/v2/tenant/[tenant name]/application/>"
echo -e "[9] Gets info about the application. \n    <GET /application/v2/tenant/[tenant name]/application/[application name]>"
echo -e "[10] Deletes an active application. \n    <DELETE /application/v2/tenant/[tenant name]/application/[application name]>"
echo -e "[11] Gets information about which tenant and application a hostname is used by. \n    <GET /application/v2/host/[hostname]>"
echo -e "[12] Put feed json file to the vespa application session which is prepared. \n    <java -jar \$VESPA_HOME/lib/jars/vespa-http-client-jar-with-dependencies.jar --verbose --file [feed json file] --host localhost --port 8080>"
echo -e "\n"
echo -e "If you want to konw the Session ID, choose 9 first.\n"

read TODO
echo -e "\n"

if [ "$TODO" != "12" ]
    then
    echo "What is the Host and Port for Vespa deploy? Default is 'localhost:19071':"
    read HOSTPORT
    if [ "$HOSTPORT" == "" ] 
        then
        HOSTPORT="localhost:19071"
    fi
    echo -e "$HOSTPORT\n"
fi

if [[ "$TODO" != "11" && "$TODO" != "12" ]]
    then
    echo "Which Tenant you want to manage? Default is 'default':"
    read TENANT
    if [ "$TENANT" == "" ] 
        then
        TENANT="default"
    fi
    echo -e "$TENANT\n"

    if [[ "$TODO" != "1" && "$TODO" != "8" && "$TODO" != "9" && "$TODO" != "10" ]]
        then
        echo "Which Session you want to manage? If you don't konw the Session ID, please left it blank:"
        read SESSION
        echo -e "\n"
    fi
fi

SERVER="http://$HOSTPORT/application/v2/tenant/$TENANT"
S="$SERVER/session/$SESSION"

if [ "$TODO" == "1" ]
    then
    echo "Use 'from' parameters? (yes/No)"
    read FROMORNOT
    if [ "$FROMORNOT" = "yes" ] 
        then
        echo "Input the 'from' url:"
        read FROM
        CMD="curl -s -X POST '$SERVER/session?from=$FROM'"
    else
        echo "Input your application path ( example: apps/demo01 ) :"
        read APP
        CMD="tar -C $APP -cf - . | gzip | curl -s --header 'Content-Type:application/x-gzip' --data-binary @- '$SERVER/session'"
    fi

elif [ "$TODO" == "2" ]
    then
    echo "Input your application path ( example: app/src/main/application ) :"
    read APP
    echo "Input the file or folder you want to put ( example: services.xml or searchdefinitions/ ) : "
    read PATH
    echo "Is the type of the PATH a folder?(yes/No)"
    read TYPE
    CMD="curl -s -X PUT --data-binary @$APP/$PATH '$S/content/$PATH'"
    if [ "$TYPE" == "yes" ]
        then
        CMD="curl -s -X PUT @$APP/$PATH '$S/content/$PATH'"
    fi

elif [ "$TODO" == "3" ]
    then
    echo "Input the path you want to read (you can left it blank): "
    read PATH
    echo "Do you want to request with param 'resursive'? (yes/No)"
    read RESCURSIVEORNOT
    RESCURSIVE=false
    if [ "$RESCURSIVEORNOT" == "yes" ]
        then
        RESCURSIVE=true
    fi
    echo "Do you want to response return status? (yes/No)"
    read STATUSORNOT
    RETURN='content'
    if [ "$STATUSORNOT" == "yes" ]
        then
        RETURN='status'
    fi
    CMD="curl -s -X GET '$S/content/$PATH?resursive=$RESCURSIVE&return=$RETURN'"
    

elif [ "$TODO" == "4" ]
    then
    echo "Input the file or folder you want to put ( example: services.xml or searchdefinitions/ ) : "
    read PATH
    CMD="curl -s -X DELETE '$S/content/$PATH'"

elif [ "$TODO" == "5" ]
    then
    CMD="curl -s -X PUT '$S/prepared'"

elif [ "$TODO" == "6"  ]
    then
    CMD="curl -s -X PUT '$S/prepared'"

elif [ "$TODO" == "7"  ]
    then
    echo "Set the 'timeout' param (default is 60 seconds) : "
    read TIMEOUT
    PARAM=""
    if [ "$TIMEOUT" == "" ]
        then
        echo "Default is 60 seconds"
    else
        PARAM="?timeout=$TIMEOUT"
    fi
    CMD="curl -s -X PUT '$S/active$PARAM'"

elif [ "$TODO" == "8"  ]
    then
    CMD="curl -s -X GET '$SERVER/application/'"

elif [ "$TODO" == "9"  ]
    then
    echo "Input the application name of the one you want to see (Default is 'default') : "
    read APPLICATION
    if [ "$APPLICATION" == "" ]
        then
        APPLICATION="default"
        echo -e "$APPLICATION\n"
    fi
    CMD="curl -s -X GET '$SERVER/application/$APPLICATION'"

elif [ "$TODO" == "10"  ]
    then
    echo "Input the application name of the one you want to see (Default is 'default') : "
    read APPLICATION
    if [ "$APPLICATION" == "" ]
        then
        APPLICATION="default"
        echo -e "$APPLICATION\n"
    fi
    CMD="curl -s -X DELETE '$SERVER/application/$APPLICATION'"

elif [ "$TODO" == "11"  ]
    then
    echo "Input the 'hostname' you want to check:"
    read HOSTNAME
    CMD="curl -s -X GET 'http://$HOSTPORT/application/v2/host/$HOSTNAME'"

elif [ "$TODO" == "12"  ]
    then
    echo "Input the host for put feed json (Default is localhost) :"
    read FEEDHOST
    if [ "$FEEDHOST" == "" ]
        then
        FEEDHOST="localhost"
    fi
    echo -e "$FEEDHOST\n"
    echo "Input the port for put feed json (Default is 8080) :"
    read FEEDPORT
    if [ "$FEEDPORT" == "" ]
        then
        FEEDPORT="8080"
    fi
    echo -e "$FEEDPORT\n"
    echo "Input the path of feed json file that you what to put:"
    read FEEDJSON
    CMD="java -jar \$VESPA_HOME/lib/jars/vespa-http-client-jar-with-dependencies.jar --verbose --file $FEEDJSON --host $FEEDHOST --port $FEEDPORT"

else
    CMD=""
    echo "Oops, what you have choosed was not in the options."
fi


echo -e "The cmd is:"
echo -e "$CMD\n"
eval $CMD
echo -e "\n"
echo -e "If the log is 'curl: command not found', just copy the command and curl by manual.\n"

