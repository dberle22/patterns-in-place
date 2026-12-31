# Data Dictionary: gold.pep_cbsa_components

One row per `(cbsa_code, vintage, year, component)` on the 2023 OMB delineations. The [YAML contract](gold__pep_cbsa_components.yml) defines the columns. Coverage counts refer to full membership, including counties outside the state that selected a CBSA. `people` is null when any required county is missing.

The warehouse has 143,055 unique rows across 935 CBSAs and 17 vintage-year observations. Independent membership counts and county sums match every published result. All 27 NY CBSAs are complete for every component and vintage-year. Nationally, seven Connecticut CBSAs lack V2020 coverage on current planning-region boundaries, and ten Puerto Rico CBSAs lack component coverage in both county files.
