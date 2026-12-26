# Jamaican Creole USGS country display names

Update 40 adds 32 country display keys under `jam` in `usgs_display_locales.json`. Names are matched to the existing USGS country identifiers; values retain the published spellings. Three names (Brazil, Japan, Pakistan) and Vietnam have the same spelling as the English identifier in the source. They are attested Jamaican Creole names, not automatically copied fallbacks.

Source: Open Grammar Project (2015), *A Gazetteer of Placenames in Jamaican*, [PDF](https://opengrammar.github.io/jam/gazetteer/gazetteer-jam.pdf). Licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Changes: selected the country entries matching Materia's canonical USGS keys, paired them with those keys, and serialized as JSON. Entries with ambiguous spelling or country identity are omitted until confirmed.

This is partial coverage (32 of 123 names); the other 91 remain unresolved. The labels and options dictionaries are unchanged. The gazetteer is a source, not an independent native-speaker review or live UI test.
