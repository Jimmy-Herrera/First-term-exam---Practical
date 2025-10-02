#!/bin/bash

URL="http://127.0.0.1:8000/login"
USER="testuser"

PASSWORD_LIST=("123" "password" "admin" "test" "1234" "12345" "Jimmy123")

for PASS in "${PASSWORD_LIST[@]}"
do
    echo "Probando contraseña: $PASS"
    RESPONSE=$(curl -s -X POST "$URL" -H "Content-Type: application/json" -d "{\"username\":\"$USER\", \"password\":\"$PASS\"}")
    echo "Respuesta: $RESPONSE"
done
