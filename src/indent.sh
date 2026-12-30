#!/bin/bash

# Indent source

echo "Indenting .c & .h..."
indent -nbfda -npcs -npsl -bli0 --no-tabs *.c *.h

