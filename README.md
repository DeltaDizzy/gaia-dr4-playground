# Gaia Data Playground
My experiments and playing around with Gaia DR4 data.

## Acknowledgements
This work has made use of data from the European Space Agency (ESA) mission *Gaia* (https://www.cosmos.esa.int/gaia), processed by the *Gaia* Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the *Gaia* Multilateral Agreement.

## `equivalent_insolation.py`
For all gaia exoplanet candidates, find the distance they would have to be at around the Sun to recieve the same insolation, and plot histograms

### ADQL Query
Data Acquired on December 2nd, 2026
```sql
    -- 1. All curated exoplanet candidate columns (ASOI, TROI, RVOI IDs & discovery params)
    e.*,

    -- 2. Host star astrometry & mean photometry
    g.ra,
    g.dec,
    g.parallax,
    g.parallax_error,
    g.phot_g_mean_mag,
    g.phot_bp_mean_mag,
    g.phot_rp_mean_mag,
    g.bp_rp,

    -- 3. Host star luminosity, radius, mass, extinction & Teff
    ap.lum_flame,
    ap.lum_flame_lower,
    ap.lum_flame_upper,
    ap.mass_flame,
    ap.radius_flame,
    ap.flags_flame,
    ap.teff_gspphot,
    ap.logg_gspphot,
    ap.mh_gspphot,
    ap.distance_gspphot,
    ap.ag_gspphot,
    ap.ebpminrp_gspphot,
    ap.radius_gspphot,

    -- 4. Two-body orbital elements
    o.solution_type,
    o.subtype,
    o.period,
    o.period_error,
    o.t_periastron,
    o.t_periastron_error,
    o.eccentricity,
    o.eccentricity_error,
    o.inclination,
    o.inclination_error,
    o.arg_periastron,
    o.arg_periastron_error,
    o.pos_ascending_node,
    o.pos_ascending_node_error,
    o.semi_major_axis,
    o.semi_major_axis_error,
    o.a_thiele_innes,
    o.b_thiele_innes,
    o.f_thiele_innes,
    o.g_thiele_innes,
    o.semi_amplitude_primary,
    o.semi_amplitude_primary_error,
    o.center_of_mass_velocity,
    o.significance,
    o.gof,
    o.flags AS nss_flags,

    -- 5. Primary & companion masses in solar masses 
    m.m1,
    m.m1_lower,
    m.m1_upper,
    m.m2,
    m.m2_lower,
    m.m2_upper,
    m.fluxratio,
    m.combination_method,
    m.flag AS mass_flag,
    m.exoplanet_candidate_hrd_proba

FROM gaiadr4.gaia_exoplanet_candidates AS e
LEFT JOIN gaiadr4.gaia_source AS g
    ON e.source_id = g.source_id
LEFT JOIN gaiadr4.ap_xp AS ap
    ON e.source_id = ap.source_id
LEFT JOIN gaiadr4.nss_two_body_orbit AS o
    ON e.source_id = o.source_id
LEFT JOIN gaiadr4.nss_masses AS m
    ON e.source_id = m.source_id
```
