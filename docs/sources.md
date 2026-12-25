# Grep sources

Udir's open data for the Norwegian curricula. Looked at on 24 December 2026.

## URLs

The data comes in three rounds. Each one gives the addresses for the next.

1. Curriculum: https://data.udir.no/kl06/v201906/laereplaner-lk20/MAT01-06
2. Set, one per grade: https://data.udir.no/kl06/v201906/kompetansemaalsett-lk20/KV1021
3. Competence aim: https://data.udir.no/kl06/v201906/kompetansemaal-lk20/KM13228

MAT01-06 has nine sets, for 2nd to 10th grade. KV1021 has 15 aims.

## What one record looks like

One competence aim, KM13228, shortened:

    kode:   KM13228
    tittel:
      tekst:
        - spraak: default, verdi: "gruppere tal og mengder ..."
        - spraak: nob,     verdi: "gruppere tall og mengder ..."

- `kode` is the short code.
- `uri` is a permanent ID. It is not an address to fetch from.
- `url-data` is the address to fetch from.

## Anything odd

- `default` is Nynorsk, not Bokmål. Ask for `nob` first.
- Some texts have no `nob`. Then use `default`.
- The sets show the aims in Nynorsk only, so each aim must be fetched by itself.
- The sets and aims have empty dates. The date is on the curriculum, in `gyldighetsperiode`.
- MAT01-06 is valid from 1 August 2026, has no end date, and replaces MAT01-05.
