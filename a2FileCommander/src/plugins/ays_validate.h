/* AYS v1. Validate every offset the player follows before enabling the VIA.
 * n is the actual file length, at most 4096. No AUX or disk writes. */
static unsigned ays_word(const unsigned char *p)
{
    return p[0] | ((unsigned)p[1] << 8);
}

static unsigned char ays_track(const unsigned char *d, unsigned n, unsigned at)
{
    unsigned start;
    unsigned char rows = d[5], c;
    if (at < 20) return 0;
    while (rows) {
        start = at;
        for (;;) {
            /* The 6502 player indexes one encoded row with Y. */
            if (at >= n || at - start >= 255) return 0;
            c = d[at++];
            if (c <= 0x60) { --rows; break; }
            if (c < 0x70) {
                if (c - 0x60 > d[10]) return 0;
            } else if (c <= 0x77) {
                if (c != 0x70) ++at;
            } else {
                if (c < 0x80 || c >= 0xc0 || c - 0x80 >= rows) return 0;
                rows -= c - 0x7f;
                break;
            }
        }
    }
    return 1;
}

static unsigned char ays_valid(const unsigned char *d, unsigned n)
{
    unsigned order, patterns, inst, at, i, j;
    unsigned char end, loop, found;
    if (n < 20 || n > 4096 || memcmp(d,"AYS\1",4) ||
        (d[4] != 3 && d[4] != 6) || !d[5] || d[5] > 64 || !d[6] ||
        !d[8] || (d[9] != 255 && d[9] >= d[8]) ||
        !d[10] || d[10] > 15 || !d[11]) return 0;
    order = ays_word(d+12);
    patterns = ays_word(d+14);
    inst = ays_word(d+16);
    if (order < 20 || order > n-d[8] || d[8] > n ||
        patterns < 20 || 2*d[11] > n || patterns > n-2*d[11] ||
        inst < 20 || 2*d[10] > n || inst > n-2*d[10]) return 0;
    for (i=0; i<d[8]; ++i) if (d[order+i] >= d[11]) return 0;
    for (i=0; i<d[10]; ++i) {
        at = ays_word(d+inst+2*i);
        if (at < 20 || at > n-5) return 0;
        end = d[at]; loop = d[at+1];
        if (end < 5 || end == 255 || end > n-at ||
            (d[at+2] > 15 && d[at+2] != 255)) return 0;
        found = 0;
        for (j=4; j<end; ++j) {
            if (j == loop) found = 1;
            if (d[at+j] & 128) ++j;
        }
        if (!found || j != end) return 0;
    }
    for (i=0; i<d[11]; ++i) {
        at = ays_word(d+patterns+2*i);
        if (at < 20 || at > n-2*d[4]) return 0;
        for (j=0; j<d[4]; ++j)
            if (!ays_track(d,n,ays_word(d+at+2*j))) return 0;
    }
    /* Optional instrument names and credits are not read by the player. */
    return 1;
}
