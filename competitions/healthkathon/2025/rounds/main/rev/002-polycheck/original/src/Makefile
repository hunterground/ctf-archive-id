CC=gcc
CFLAGS=-O2 -s
BIN=polycheck

all: $(BIN)

$(BIN): polycheck.c
	$(CC) $(CFLAGS) -o $@ $<

clean:
	rm -f $(BIN)
