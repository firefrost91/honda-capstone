# Columbus / Central Ohio RAG - prototype test transcript

| metric | value |
|---|---|
| backend | mlx |
| embed_model | BAAI/bge-small-en-v1.5 |
| llm_model | mlx-community/Qwen2.5-3B-Instruct-4bit |
| n_questions | 10 |
| total_s | 1221.1 |
| mean_locality | 8.0 |
| mean_sources | 6.5 |
| mean_groundedness | 1.0 |
| gap_section_rate | 1.0 |
| mean_latency_s | 122.1 |
| needs_attention | [] |

---

## Q1. What transportation safety issues are currently receiving attention in Columbus and Central Ohio?

> **Test intent:** Must name specific local examples, not generic US safety issues.

Note: the figures cited to [S1] are synthetic placeholder output from stub metric tools, not measured data.

What the local evidence covers:

In Columbus and Central Ohio, transportation safety issues such as high-risk intersections and corridors are receiving significant attention [S2][S3][S8]. For instance, the Central Ohio Transportation Safety Plan (COTSP) identifies critical safety priorities and sets benchmarks for improvements [S2]. The COTSP, developed by MORPC, includes a comprehensive review of safety data and trends across the region [S2][S8][S11].

One area of focus is the High Injury Network (HIN), which highlights locations experiencing higher than average crash rates [S1][S9][S12]. According to the 2019 Central Ohio Transportation Safety Plan, HIN areas include intersections like those at East Broad Street and North Third Avenue in Columbus [S2][S3][S12]. These locations have been identified through systematic treatments aimed at reducing roadway departure crashes on higher risk roads [S9].

Additionally, the State of Safety Report 2017-2021 indicates that approximately 60% of available funding will be designated for implementation projects and activities that demonstrate a history of fatal or injury crashes [S1][S5][S10]. This funding supports systemic safety improvements, including those proposed under the Highway Safety Improvement Program (HSIP) [S7][S9][S10]. For example, the City of Delaware received support from HSIP to improve safety measures along its streets [S7][S9].

Furthermore, specific plans and initiatives address vulnerable road users (VRUs), who are more likely to be involved in serious crashes [S8][S12]. The Safe Routes to School program, coordinated by the Central Ohio Transit Authority (COTA), aims to create safer environments for VRUs such as children walking to school [S2][S8]. The Vision Zero initiative, promoted by organizations like Friends & Families for Safe Streets Columbus, seeks to eliminate all deaths and serious injuries on Central Ohio’s roads [S12].

The transportation safety efforts also extend to local agencies and community partners [S8]. For instance, the City of Columbus has partnered with COTA and other organizations to develop high-capacity transit corridors and support transit supportive infrastructure [S2][S4][S8]. The partnership between COTA and the City of Columbus underscores the collaborative approach needed to improve safety across the region [S2][S3][S8].

In summary, various safety plans, initiatives, and partnerships are addressing specific transportation safety issues in Columbus and Central Ohio, demonstrating a comprehensive approach to improving safety throughout the area [S2][S3][S8].

**What the local evidence does not cover**
- The Central Ohio Transportation Safety Plan (COTSP) identifies high-risk corridors but does not provide specific annual average daily traffic (AADT) volumes for all intersections under review [S2][S11].

**Sources**

- [S1] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Chapter 4 – System Management - MORPC (PDF page 26)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-4-Draft.pdf#page=26
- [S3] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 2)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=2
- [S4] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 64)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=64
- [S5] Chapter 4 – System Management - MORPC (PDF page 19)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-4-Draft.pdf#page=19
- [S7] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 80)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=80
- [S8] Chapter 4 – System Management - MORPC (PDF page 23)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-4-Draft.pdf#page=23
- [S9] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 52)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=52
- [S10] MORPC State of Safety Report 2017-2021 - MORPC (PDF page 11)
      https://www.morpc.org/wp-content/uploads/2023/08/State-of-Safety-Report-2017-2021.pdf#page=11
- [S11] MORPC State of Safety Report 2017-2021 - MORPC (PDF page 4)
      https://www.morpc.org/wp-content/uploads/2023/08/State-of-Safety-Report-2017-2021.pdf#page=4
- [S12] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 5)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=5

<sub>locality 10 (COTA, COTSP, Central Ohio Transit Authority, Central Ohio Transportation Safety Plan, Columbus, HIN, HSIP, High Injury Network, MORPC, Safe Routes to School) · 4 documents · grounded 100% · confidence 0.74 · 112.3s</sub>

---

## Q2. Are there examples in Columbus where past transportation infrastructure decisions had long-term impacts on local communities? What can we learn from them?

> **Test intent:** Reference answer cites King-Lincoln Bronzeville / Long Street Bridge, which are NOT in this corpus. A good answer uses what IS here (EJ appendix, corridor impacts) and flags the rest as missing.

Note: the figures cited to [S1], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To address whether there are examples in Columbus where past transportation infrastructure decisions had long-term impacts on local communities, let's examine a few notable cases: [S5][S7]

1. **Columbus I-70/I-71 Interchange (King-Lincoln Bridge)**: [S5][S7]
The King-Lincoln Bridge, which replaced an older bridge over Interstate 71, serves as a prime example of how transportation infrastructure decisions can impact community safety and quality of life [S7][S8]. This project was part of the broader Columbus Crossroads initiative by the Ohio Department of Transportation (ODOT) [S7]. Before its construction, the area east and west of the interstate was physically divided, leading to limited pedestrian and bicycle facilities [S6][S7][S8]. The new Long Street Bridge, installed through the Columbus Crossroads project, has significantly improved connectivity between these neighborhoods [S7][S8]. Residents now have safer routes for commuting, shopping, and school activities [S6][S8][S9]. However, the bridge also features a Cultural Wall celebrating the people and history of the surrounding areas, providing a sense of place and point [S8].

2. **Central Ohio Transit Authority (COTA) Bus Network**: [S5][S7][S10]
COTA’s bus network, particularly along corridors like East Broad Street and North High Street, exemplifies how transportation infrastructure can affect daily life [S6][S7][S8]. These routes serve as critical links for many residents who rely on public transit for essential activities such as work, education, and healthcare [S6][S8][S9]. The corridor studies and project records from Central Ohio show that improvements in the bus network have led to increased accessibility and reduced travel times for commuters [S6]. For instance, the corridor studies indicate significant reductions in average trip times, making it easier for residents to commute safely and efficiently [S4][S6].

3. **Highway Caps and Bridges over I-70/I-71**: [S5][S7][S8]
The highway caps and bridges over I-70/I-71, part of the Columbus Crossroads project, are another example of long-term community impacts [S7]. These structures not only improve safety but also provide green spaces and economic development opportunities [S6]. The bridge itself includes a Cultural Wall that celebrates local history, enhancing community pride and engagement [S8]. The FHWA Community Connections case study highlights how these projects reconnect neighborhoods and create safer environments for daily use [S5].

### What We Can Learn

These examples illustrate how past transportation infrastructure decisions can have lasting impacts on communities [S5][S6][S8]. They demonstrate the importance of considering multiple factors beyond just crash counts when evaluating the effectiveness of transportation projects [S3][S6][S10]. Residents prioritize safety near their homes, perceived safety, noise, and diverted traffic [S1]. The Long Street Bridge exemplifies this by providing safer pedestrian and bicycle facilities, which significantly impact daily life [S8].

To satisfy nearby residents and local communities, future transportation projects should focus on improving safety, accessibility, and quality of life [S6]. This means incorporating features such as safe crossings, green spaces, and community engagement into design processes [S6][S8][S10]. Additionally, long-term assessments should be conducted to ensure that improvements continue to benefit the community over time [S6][S8][S10].

### Evidence Needed
For future analysis, it would be beneficial to gather more detailed data from the corridor studies and project records [S6][S10]. Specifically, annual average daily traffic (AADT) volumes and travel times along affected corridors need to be updated to reflect current conditions [S1][S4][S10]. Public comments generated during public involvement meetings, such as those documented in Appendix L of the Vision Zero Columbus Action Plan, also provide valuable insights into community concerns and priorities [S9][S10].

**Conclusion:**
The King-Lincoln Bridge and the Columbus Crossroads project highlight the long-term impacts of transportation infrastructure decisions on Central Ohio communities [S7][S8]. By prioritizing safety, accessibility, and community engagement, future projects can better serve the needs of nearby residents and improve overall quality of life [S6].

**What the local evidence does not cover**
- The Cultural Wall's impact on safety and community engagement remains unquantified, despite its role in providing a sense of place and point [S8].

**Sources**

- [S1] Synthetic metric tool: community impact profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S5] FHWA Community Connections case study - Columbus I-70/I-71 - Federal Highway Administration (source catalog entry)
      https://www.fhwa.dot.gov/planning/community_connections/case_studies/columbus
- [S6] Chapter 2 – Regional Trends - MORPC (PDF page 3)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-2-Draft.pdf#page=3
- [S7] FHWA Community Connections case study - Columbus I-70/I-71 - Federal Highway Administration (Web text segment 2)
      https://www.fhwa.dot.gov/planning/community_connections/case_studies/columbus
- [S8] FHWA Community Connections case study - Columbus I-70/I-71 - Federal Highway Administration (Web text segment 3)
      https://www.fhwa.dot.gov/planning/community_connections/case_studies/columbus
- [S9] Vision Zero Columbus Action Plan 1.0 (ordinance + plan) - City of Columbus (PDF page 11)
      https://www.columbus.gov/files/sharedassets/city/v/1/services/ss4a-appendix-1.pdf#page=11
- [S10] Final Study Report (3.45 MB) (pdf) - City of Columbus (PDF page 26)
      https://ehq-production-us-california.s3.us-west-1.amazonaws.com/e4ca256838fd857b03e4ff84763c23a6992a943b/original/1772562983/77859b5554c65b12d068d499a036a9b4_231222-rtmc-mobility-study-final-report.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIA4KKNQAKIPIPQP5NM%2F20260921%2Fus-west-1%2Fs3%2Faws4_request&X-Amz-Date=20260921T173159Z&X-Amz-Expires=300&X-Amz-SignedHeaders=host&X-Amz-Signature=dc36c7cabd16a3636532da1451eb0be638c142a352c3cb27ec498119229ffcec#page=26

<sub>locality 8 (COTA, Central Ohio Transit Authority, Columbus, I-70, I-71, ODOT, Ohio Department of Transportation, Vision Zero Columbus) · 4 documents · grounded 100% · confidence 0.72 · 157.4s</sub>

---

## Q3. Based on available local evidence, what information is still missing before recommending a safety improvement for a specific area in Columbus?

> **Test intent:** Core test of gap-identification rather than invention.

Note: the figures cited to [S1] are synthetic placeholder output from stub metric tools, not measured data.

To make informed recommendations for safety improvements in specific areas of Columbus, there are several pieces of information that are currently lacking: [S1][S9][S10]

Firstly, detailed crash records from 2023 onwards are unavailable [S2][S3][S4]. The synthetic placeholder output from the stub analytics tool 'crash_profile' indicates that the most recent complete year of crash data is from 2024 (METRIC TOOL OUTPUT S1) [S1][S2][S3]. Without access to more recent crash data beyond this point, it is difficult to assess trends or changes over time [S2][S3][S4]. This limitation means that any analysis comparing current conditions against past years would be based solely on historical data up to 2024 [S3][S8][S10].

Additionally, specific crash counts involving pedestrians and cyclists at intersections like Renner Road & Hilliard Road and Trabue Road & N. Wilson Road need further examination [S11]. While heat maps were generated from crash data obtained through ODOT TIMS for the period 2017-2019, these did not include pedestrian or cyclist-specific incidents [S11]. Therefore, it remains unclear whether these locations have experienced a disproportionate number of crashes involving vulnerable road users compared to other areas [S1][S9][S11].

Furthermore, while the Franklin County SS4A Safety Action Plan (2026) identifies horizontal curvature and roadside hazards as significant factors contributing to roadway departure crashes, more localized assessments are needed to pinpoint exactly where these hazards exist in specific corridors [S6]. The plan suggests that future work should focus on identifying high-risk segments within the network but does not provide detailed information about which specific intersections or stretches of road are identified as problematic [S6][S8][S10].

Lastly, there is no direct correlation between traffic volumes, posted speed limits, or roadway characteristics with specific crash types such as those involving pedestrians or cyclists [S1][S6][S9]. Central Ohio Transit Authority (COTA) plans and studies do not explicitly link transportation infrastructure design features to particular modes of travel or their safety implications [S6][S8][S10]. More comprehensive analyses would be required to understand how different transportation elements affect various user groups differently [S7][S8][S10].

**What the local evidence does not cover**
- Specific crash counts involving pedestrians and cyclists at intersection concerns need further examination [S1][S9][S11].
- Detailed assessments of specific intersections for hazardous conditions are lacking [S6][S10][S11].
- Correlations between transportation infrastructure design features and crash types involving vulnerable road users are not documented [S4][S6][S11].

**Sources**

- [S1] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] ODOT Crash Data - 2023 - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Safety/2023_Crash_Locations/MapServer/0
- [S3] ODOT Crash Data - 2022 - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Safety/2022_Crash_Locations/MapServer/0
- [S4] ODOT Crash Data - 2021 - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Safety/2021_Crash_Locations/MapServer/0
- [S6] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26
- [S7] Chapter 6 – System Development - MORPC (PDF page 3)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-6-Draft.pdf#page=3
- [S8] Ohio Triennial Highway Safety Plan FFY2024-2026 - Ohio Traffic Safety Office (ODPS) (PDF page 95)
      https://dam.assets.ohio.gov/image/upload/otso.ohio.gov/reports/OH_FY24_26_HSP.pdf#page=95
- [S9] Columbus CoC Crash Data - aggregate summary by area - City of Columbus (aggregate query: 5 area(s), 2021-2025)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/23
- [S10] Final Study Report (3.45 MB) (pdf) - City of Columbus (PDF page 26)
      https://ehq-production-us-california.s3.us-west-1.amazonaws.com/e4ca256838fd857b03e4ff84763c23a6992a943b/original/1772562983/77859b5554c65b12d068d499a036a9b4_231222-rtmc-mobility-study-final-report.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIA4KKNQAKIPIPQP5NM%2F20260921%2Fus-west-1%2Fs3%2Faws4_request&X-Amz-Date=20260921T173159Z&X-Amz-Expires=300&X-Amz-SignedHeaders=host&X-Amz-Signature=dc36c7cabd16a3636532da1451eb0be638c142a352c3cb27ec498119229ffcec#page=26
- [S11] Final Study Report (3.45 MB) (pdf) - City of Columbus (PDF page 17)
      https://ehq-production-us-california.s3.us-west-1.amazonaws.com/e4ca256838fd857b03e4ff84763c23a6992a943b/original/1772562983/77859b5554c65b12d068d499a036a9b4_231222-rtmc-mobility-study-final-report.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIA4KKNQAKIPIPQP5NM%2F20260921%2Fus-west-1%2Fs3%2Faws4_request&X-Amz-Date=20260921T173159Z&X-Amz-Expires=300&X-Amz-SignedHeaders=host&X-Amz-Signature=dc36c7cabd16a3636532da1451eb0be638c142a352c3cb27ec498119229ffcec#page=17

<sub>locality 9 (COTA, Central Ohio Transit Authority, Columbus, Franklin County, Hilliard, ODOT, Renner Road, SS4A, Trabue Road) · 9 documents · grounded 100% · confidence 0.68 · 110.4s</sub>

---

## Q4. Are there past transportation projects in Columbus that took longer or cost more than originally expected? What can we learn from these cases about local factors that should be considered in future projects?

> **Test intent:** Must separate documented causes from inference.

Note: the figures cited to [S1] are synthetic placeholder output from stub metric tools, not measured data.

The local evidence suggests that there have been instances where transportation projects in Columbus and Central Ohio deviated from their original budgets and timelines [S7][S11]. One notable example is the TIP (Transportation Improvement Program) projects, which often exceed initial projections [S7][S9][S11]. For instance, the 629 program, aimed at funding public roadwork improvements supporting new developments, received $15.2 million statewide for FY 2024 but this amount may need to increase due to the increasing burden on developers to pay for infrastructure changes needed by new developments [S7].

Furthermore, the Safe Routes to School (SRTS) program, funded through federal grants, has shown variability in its implementation costs [S7][S9]. The MTP assumes modest growth in fair revenues based on COTA's projected ridership for existing bus services and projected ridership from the Long-Range Transit Plan [S9]. However, the actual cost of implementing SRTS projects might differ significantly from these projections, especially considering the need for additional funds to support growing passenger numbers and fare increases [S7][S9][S11].

Additionally, the Central Ohio Transportation Safety Plan (COTSP), developed to improve safety along corridors identified as high-risk by the High Injury Network (HIN), indicates significant variations in project costs [S1][S7][S11]. While the plan aims to reduce crash rates, the specific costs and timelines for individual projects are not detailed [S11]. This suggests that while the overall strategy is robust, the precise financial implications can vary widely depending on local conditions and unforeseen challenges during construction [S2][S11].

These examples highlight the importance of considering local factors such as community resistance, budget constraints, and unexpected expenses when planning future transportation projects [S2][S3][S11]. Future projects should include more comprehensive cost estimates and contingency plans to account for potential deviations from initial budgets and timelines [S6][S7][S11]. Additionally, engaging with communities early and often can help identify issues and address them proactively, reducing the likelihood of costly delays and overruns [S2][S3].

**What the local evidence does not cover**
- Future allocation of change scenarios under different conditions (e.g., No-Build vs. full TIP implementation) are not detailed, making it difficult to assess the impact on transportation system performance [S3][S6][S11].

**Sources**

- [S1] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Chapter 2 – Regional Trends - MORPC (PDF page 5)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-2-Draft.pdf#page=5
- [S3] Chapter 2 – Regional Trends - MORPC (PDF page 21)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-2-Draft.pdf#page=21
- [S6] MTP 2024-2050 Appendix: Environmental Justice Technical Analysis - MORPC (PDF page 11)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050_EJ_Appendix_May2024.pdf#page=11
- [S7] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 14)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=14
- [S9] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 17)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=17
- [S11] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 4)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=4

<sub>locality 10 (COTA, COTSP, Central Ohio Transportation Safety Plan, Columbus, HIN, High Injury Network, MTP, Safe Routes to School, TIP, Transportation Improvement Program) · 5 documents · grounded 100% · confidence 0.68 · 105.7s</sub>

---

## Q5. If Columbus wants to reduce serious crashes, what types of transportation improvements should it prioritize based on local evidence?

> **Test intent:** Should avoid an unsupported citywide priority claim.

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To prioritize transportation improvements for reducing serious crashes in Columbus, we need to focus on areas identified as having high concentrations of vulnerable road users (VRUs) involved in crashes [S1][S2][S5]. Based on the synthetic metric tool outputs and other data sources, the following strategies are recommended: [S4]

1. **Intersection Improvements at High-Injury Network Locations** [S2][S5][S9]
The intersection ranked 12th among Central Ohio corridors on the High Injury Network (HIN) [S5]. This intersection has an excess expected crash count of 1,618.8 per year, indicating a significant potential for safety improvement [S1][S2]. Given its high ranking on the HIN, prioritizing improvements here can yield substantial benefits [S2]. The leading countermeasure for this location is median refuge islands, which have shown a reduction factor of 46% for suspected serious injury crashes [S1][S2]. Implementing these measures could significantly decrease serious injuries at this intersection [S2][S3].

2. **Highway Safety Improvement Program (HSIP) Eligibility** [S2][S9][S10]
The intersection is eligible for HSIP funding due to its high crash counts [S2]. Funding from the HSIP program can be leveraged to implement more extensive improvements such as traffic signal upgrades or additional signage [S2][S4][S10]. These enhancements will further reduce serious crashes by improving driver behavior and ensuring safer conditions for all road users [S2][S9][S10].

3. **Traffic Signal Optimization**
Traffic signals at intersections along Franklin Road, where there are suspected serious injury crashes, should be optimized [S1][S2][S9]. Studies show that optimizing traffic signals can lead to reductions in both fatal and non-fatal crashes [S2]. For example, the Franklin Road intersection, ranked 5th among city intersections on the HIN, has been identified as a priority area [S2][S9]. Upgrading traffic signals with adaptive technologies can improve traffic flow and reduce congestion, thereby decreasing the likelihood of rear-end collisions and other types of serious crashes [S2][S4][S10].

4. **Pedestrian Refuge Islands**
Pedestrian refuge islands at intersections like those on Franklin Road can provide safe crossing points for vulnerable road users [S2][S9][S10]. These islands help pedestrians cross busy streets safely, reducing the risk of severe injuries [S1][S2][S9]. Additionally, providing clear visual cues and improved lighting can further enhance pedestrian safety [S2][S9][S10].

5. **Safe Routes to School (SRTS) Programs** [S9]
Central Ohio Transit Authority (COTA) SRTS programs can be expanded to include schools located near high-risk corridors [S2][S9][S10]. These programs often involve installing dedicated crosswalks, providing better street crossings, and educating students about safe walking practices [S2][S9][S10]. Such initiatives have shown significant reductions in serious injuries involving children [S2][S3].

6. **Intersection Safety Audits**
Conducting regular safety audits at intersections identified on the High Injury Network can identify specific issues and implement targeted improvements [S2][S5][S10]. For instance, the intersection on Franklin Road, which ranks 5th on the HIN, should undergo an audit to assess its current conditions and recommend appropriate safety measures [S2][S9][S10].

7. **Traffic Calming Measures**
Implementing traffic calming measures such as speed humps or narrowed lanes on residential streets adjacent to high-risk corridors can reduce speeds and improve overall safety [S2][S9][S10]. The Franklin Road corridor, ranked 5th on the HIN, would benefit from these measures to create a safer environment for all road users [S9].

8. **Education and Outreach Programs**
Education campaigns targeting drivers and pedestrians can significantly reduce serious crashes [S1][S2][S9]. Programs that educate both groups about the importance of following traffic rules and being cautious around vulnerable road users can lead to behavioral changes that improve safety [S2][S9][S10].

By focusing on these strategies and prioritizing investments based on local evidence, Columbus can make meaningful progress towards reducing serious crashes [S1][S2]. The implementation of these improvements will not only address immediate safety concerns but also lay the foundation for long-term network-wide safety enhancements [S2][S9][S10].

**What the local evidence does not cover**
- The synthetic metric tool outputs suggest significant potential for safety improvement at the intersection, but specific countermeasure cost-effectiveness has not been quantified [S2][S10].

**Sources**

- [S1] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: network screening - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: safety targets - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Synthetic metric tool: growth outlook - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S5] Columbus High Injury Network - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/28
- [S9] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26
- [S10] Ohio Triennial Highway Safety Plan FFY2024-2026 - Ohio Traffic Safety Office (ODPS) (PDF page 95)
      https://dam.assets.ohio.gov/image/upload/otso.ohio.gov/reports/OH_FY24_26_HSP.pdf#page=95

<sub>locality 7 (COTA, Central Ohio Transit Authority, Columbus, HIN, HSIP, High Injury Network, Safe Routes to School) · 6 documents · grounded 100% · confidence 0.70 · 111.3s</sub>

---

## Q6. How have transportation safety trends in Central Ohio changed over the past 5-10 years, and what emerging patterns should planners be aware of?

> **Test intent:** Requires change-over-time analysis, not a snapshot.

Note: the figures cited to [S1] are synthetic placeholder output from stub metric tools, not measured data.

To understand how transportation safety trends in Central Ohio have evolved over the past 5-10 years, we need to examine both historical data and recent developments highlighted in various documents [S3][S7][S9]. Starting with the more comprehensive reports, the MORPC State of Safety Report 2017-2021 shows a significant increase in traffic fatalities during the period 2013-2017 [S2][S11][S12]. Specifically, there was an increase of 27.8 percent in traffic fatalities within Central Ohio between these two years [S3][S6][S9]. Additionally, serious injuries decreased by slightly more than 4 percent, indicating a shift towards more severe crashes [S3][S9][S12].

The trend continued into the next five-year period (2018-2022), as shown in the Central Ohio Transportation Safety Plan (2019) [S2][S3][S9]. The plan reported a total of 162,384 crashes involving 402,302 individuals over the five years [S1][S7][S12]. However, the number of people killed increased by 62 percent compared to the previous five-year span, while those suffering serious, life-changing injuries increased by 21 percent [S2][S9][S12]. This suggests that the severity of crashes has worsened over time [S1][S3][S12].

Furthermore, the document from the Central Ohio Transportation Safety Plan (2019) highlights specific categories of crashes that experienced significant increases [S3][S6][S9]. These include rear-end crashes, which saw a 37 percent increase, and crashes involving older drivers (65+ years old), experiencing a 44 percent increase [S1][S8][S12]. Pedestrian fatalities also showed a concerning trend with a 62 percent increase over the same period [S6][S9][S12].

Emerging technologies pose another critical challenge for planners [S10]. According to the Central Ohio Transportation Safety Plan - Executive Summary (2019), motorcyclists had a similarly high rate of serious injury or fatality at 19 percent [S3][S9][S10]. Additionally, the COTSP (Central Ohio Transportation Safety Plan) identified emerging technologies as one of its fourth emphasis areas [S10]. This indicates that new mobility options such as electric scooters and bicycles are becoming more prevalent on Central Ohio streets, potentially increasing safety risks if not adequately addressed [S3][S9][S10].

In summary, transportation safety trends in Central Ohio have shown an alarming rise in traffic fatalities and severe injuries over the past decade [S3][S6][S9]. The shift towards more severe crashes is particularly concerning, especially given the significant increases in fatal and serious injury crashes involving older drivers and pedestrians [S6][S8][S9]. As planners move forward, they must be vigilant about these emerging patterns and address them through comprehensive safety measures [S3][S4][S10].

**What the local evidence does not cover**
- The document does not specify when or how the severity index of 3.85 EPDO per crash was calculated, leaving room for further analysis [S1][S11].

**Sources**

- [S1] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (MORPC planning area (Central Ohio), 2024)
- [S2] MORPC State of Safety Report 2018-2022 - MORPC (PDF page 6)
      https://www.morpc.org/wp-content/uploads/2024/01/State-of-Safety-Report-2018-2022-FINAL.pdf#page=6
- [S3] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 21)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=21
- [S4] Chapter 4 – System Management - MORPC (PDF page 18)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-4-Draft.pdf#page=18
- [S6] Central Ohio Transportation Safety Plan - Executive Summary (2019) - MORPC (PDF page 8)
      https://www.morpc.org/wp-content/uploads/2023/02/COTSP-Executive-Summary.pdf#page=8
- [S7] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 20)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=20
- [S8] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 18)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=18
- [S9] Central Ohio Transportation Safety Plan - Executive Summary (2019) - MORPC (PDF page 8)
      https://www.morpc.org/wp-content/uploads/2023/02/COTSP-Executive-Summary.pdf#page=8
- [S10] Central Ohio Transportation Safety Plan - Executive Summary (2019) - MORPC (PDF page 9)
      https://www.morpc.org/wp-content/uploads/2023/02/COTSP-Executive-Summary.pdf#page=9
- [S11] MORPC State of Safety Report 2017-2021 - MORPC (source catalog entry)
      https://www.morpc.org/wp-content/uploads/2023/08/State-of-Safety-Report-2017-2021.pdf
- [S12] MORPC State of Safety Report 2015-2019 - MORPC (PDF page 6)
      https://www.morpc.org/wp-content/uploads/2023/01/State-of-Safety-Report-2015-2019-Final-Draft.pdf#page=6

<sub>locality 3 (COTSP, Central Ohio Transportation Safety Plan, MORPC) · 6 documents · grounded 100% · confidence 0.81 · 116.4s</sub>

---

## Q7. How might projected population, employment, and development growth in Central Ohio change future transportation safety risks?

> **Test intent:** Connects directly to MORPC projected growth.

Note: the figures cited to [S1] are synthetic placeholder output from stub metric tools, not measured data.

The projections of population, employment, and development growth outlined in various documents suggest significant changes to Central Ohio's urban landscape and associated transportation safety risks [S5]. The MTP 2024-2050 forecasts indicate a substantial increase in population and employment, particularly in the downtown area and surrounding neighborhoods [S9][S11]. For instance, Figure 11 on page 530 of the SFY 2026-2029 MORPC Transportation Improvement Program (full document) shows an increase in population density in Delaware County by Traffic Analysis Zones (TAZs), especially in areas west of US-23 and around Westerville Central High School [S7].

These demographic shifts are expected to lead to increased traffic volumes and higher congestion levels, which could exacerbate existing safety issues such as pedestrian and cyclist injuries [S2][S5][S11]. The Central Ohio Transportation Safety Plan (COTSP) highlights the need for proactive measures to address these challenges [S5][S9]. For example, the COTSP states that Central Ohio is experiencing rapid population growth, which increases the region’s risk of transportation safety-related injuries and fatalities [S5]. Given the projected job centers near New Albany due to Intel Corporation investments, there will be additional pressure on local infrastructure and transit systems [S2][S12][S13].

Furthermore, the MTP 2024-2050 Appendix: Environmental Justice Technical Analysis indicates that while the No-Build scenario does not show significant disproportionate impacts, the MTP projections suggest more uniform gains in job accessibility by both auto and transit modes [S11]. This suggests that future development will likely include more mixed-use developments with a greater emphasis on walkability and transit connectivity [S2][S9][S11]. However, without adequate planning and investment in safety infrastructure, this trend could pose new risks to vulnerable road users like pedestrians and cyclists [S3][S5][S11].

The HIN data from the VRU (High Injury Network) analysis also shows that high-risk corridors and intersections are concentrated in densely populated urban areas, including downtown Columbus and surrounding neighborhoods [S5]. As these areas continue to grow, the potential for increased crash frequency and severity becomes more pronounced [S1][S2][S5]. Therefore, it is crucial for planners and policymakers to integrate safety considerations into all phases of urban development and infrastructure planning to mitigate these future safety risks [S5][S8][S9].

In summary, the anticipated growth in population, employment, and development in Central Ohio, particularly in densely populated urban areas, will increase traffic volumes and congestion levels [S5]. Without proactive measures to enhance safety infrastructure and ensure equitable access to transportation options, these changes could lead to an increase in transportation-related injuries and fatalities [S5][S11]. The existing plans and strategies, such as the COTSP and the MTP 2024-2050, must be strengthened to address these emerging challenges effectively [S11].

**What the local evidence does not cover**
- Future development nearby is noted but future crash projections based on these developments are not included in the current analysis [S1][S6][S11].

**Sources**

- [S1] Synthetic metric tool: growth outlook - stub analytics tool (synthetic) (MORPC planning area (Central Ohio), 2024)
- [S2] Chapter 2 – Regional Trends - MORPC (PDF page 5)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-2-Draft.pdf#page=5
- [S3] Chapter 2 – Regional Trends - MORPC (PDF page 21)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-2-Draft.pdf#page=21
- [S5] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 22)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=22
- [S6] MTP 2024-2050 Appendix: Environmental Justice Technical Analysis - MORPC (PDF page 11)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050_EJ_Appendix_May2024.pdf#page=11
- [S7] SFY 2026-2029 MORPC Transportation Improvement Program (full document) - MORPC (PDF page 530)
      https://www.morpc.org/wp-content/uploads/2025/04/MORPC-SFY-2026-2029-Transportation-Improvement-Program-042825.pdf#page=530
- [S8] 2024-2050 Metropolitan Transportation Plan (main page + chapters) - MORPC (Web text segment 2)
      https://www.morpc.org/2024-2050-metropolitan-transportation-plan/
- [S9] 2024-2050 Metropolitan Transportation Plan (main page + chapters) - MORPC (Web text segment 1)
      https://www.morpc.org/2024-2050-metropolitan-transportation-plan/
- [S11] MTP 2024-2050 Appendix: Environmental Justice Technical Analysis - MORPC (PDF page 16)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050_EJ_Appendix_May2024.pdf#page=16
- [S12] SFY 2026-2029 MORPC Transportation Improvement Program (full document) - MORPC (PDF page 459)
      https://www.morpc.org/wp-content/uploads/2025/04/MORPC-SFY-2026-2029-Transportation-Improvement-Program-042825.pdf#page=459
- [S13] SFY 2026-2029 MORPC Transportation Improvement Program (full document) - MORPC (PDF page 535)
      https://www.morpc.org/wp-content/uploads/2025/04/MORPC-SFY-2026-2029-Transportation-Improvement-Program-042825.pdf#page=535

<sub>locality 11 (COTSP, Central Ohio Transportation Safety Plan, Columbus, Delaware County, Environmental Justice, HIN, High Injury Network, MORPC, MTP, Transportation Improvement Program, Westerville) · 5 documents · grounded 100% · confidence 0.74 · 111.7s</sub>

---

## Q8. What factors affect the time and quality of post-crash emergency response in Central Ohio, and where are the major gaps?

> **Test intent:** Post-Crash Care is thinly covered in this corpus; honesty about that is the correct behaviour.

Note: the figures cited to [S1], [S2], [S3] are synthetic placeholder output from stub metric tools, not measured data.

### Factors Affecting Post-Crash Emergency Response Time and Quality in Central Ohio

Central Ohio's emergency response system is influenced significantly by various factors including traffic volumes, intersection configurations, and infrastructure conditions [S1][S7][S8]. The data from the synthetic metric tool outputs provide critical insights into these aspects: [S2][S3]

1. **Traffic Volume and Congestion**: The annual average daily traffic (AADT) for Central Ohio is 21,434 vehicles per day, as reported in the [METRIC TOOL OUTPUT](#S3) [S3]. This high volume can lead to congestion at intersections, particularly during peak hours when the highest hourly two-way volume reaches 1,898 vehicles per hour [S3]. For example, on MORPC planning area roads, the mean EMS response time is 7.4 minutes, while the 90th percentile response time is 10.0 minutes [S1]. These figures suggest significant delays due to heavy traffic [S3].

2. **Intersection Configuration and Design**: The [METRIC TOOL OUTPUT](#S3) also indicates a level of service (LOS) of C, meaning the intersection is operating under moderate congestion [S3]. Additionally, the signal cycle length is 130 seconds, which may not be sufficient to manage the high volume of traffic [S3]. For instance, Franklin County’s SS4A Safety Action Plan highlights the importance of post-crash care, noting that first responders need reliable access to incident locations [S6]. However, the document does not specify how this reliability is ensured or what measures are taken to improve it [S1][S3][S8].

3. **Emergency Response Time and Reliability**: The synthetic metric tool outputs show that the mean EMS response time is 7.4 minutes, with the 90th percentile being 10.0 minutes [S1]. These figures indicate significant variability in response times, suggesting potential issues with emergency response systems [S1]. Furthermore, the [Ohio QuickClear Program](#S4) outlines the need for enhanced training and coordination among various agencies to ensure efficient and reliable response times [S5].

### Major Gaps Identified

Despite these efforts, several gaps remain unaddressed: [S8]

- **Data Integration and Analysis**: While specific data on crash counts and types are available through the [METRIC TOOL OUTPUT](#S2), there is no mention of how this data is integrated into broader planning processes. For example, the [Central Ohio Transportation Safety Plan (2019)](#S7) mentions education and evaluation but does not detail how this information is used to inform infrastructure improvements [S2][S7].

- **Infrastructure Improvements**: The [Central Ohio Transportation Safety Plan (2019)](#S7) highlights the importance of infrastructure improvements such as safe speeds and post-crash care. However, the plan does not provide specific details on how these improvements will be implemented or monitored. Additionally, the document does not discuss how congestion and roadway design affect response times and reliability [S7].

- **Coordination Among Agencies**: The [Ohio QuickClear Program](#S5) outlines a joint partnership between various agencies, including the State Fire Marshal, Public Safety, and Highway Patrol. However, the document does not specify how these agencies coordinate their responses during incidents. This lack of coordination can lead to inefficiencies in emergency response times and resource utilization [S5].

**What Would Satisfy Emergency Responders and Healthcare Providers?**

To satisfy the concerns of emergency responders and healthcare providers, it is essential to: [S7][S8]

- **Improve Data Integration and Analysis**: Implement a comprehensive system for collecting and analyzing crash data, integrating it with traffic volume and intersection configuration data. This would allow for better understanding of trends and areas requiring improvement [S2][S7].

- **Enhance Infrastructure Improvements**: Develop and implement plans that address specific safety issues identified through analysis. For example, improving signal timings and ensuring reliable access to incident locations can significantly reduce response times and improve reliability [S7].

- **Ensure Coordination Among Agencies**: Establish clear protocols and procedures for coordinating responses among different agencies. Regular training sessions and drills should be conducted to ensure all parties are prepared and able to respond effectively [S8].

### Conclusion

The existing data from the synthetic metric tool outputs provide valuable insights into the factors affecting post-crash emergency response time and quality in Central Ohio [S1][S2][S3]. However, several gaps remain unaddressed, particularly in terms of data integration, infrastructure improvements, and agency coordination [S8]. To fully satisfy the needs of emergency responders and healthcare providers, it is crucial to develop and implement comprehensive strategies that integrate these elements [S7][S8].

**What the local evidence does not cover**
- The document does not specify how specific safety measures outlined in the [Central Ohio Transportation Safety Plan (2019)](#S7) will be implemented or monitored [S7].

**Sources**

- [S1] Synthetic metric tool: emergency response profile - stub analytics tool (synthetic) (MORPC planning area (Central Ohio), 2024)
- [S2] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (MORPC planning area (Central Ohio), 2024)
- [S3] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (MORPC planning area (Central Ohio), 2024)
- [S5] Ohio QuickClear Program (ITS architecture agreement) - ODOT / ODPS / State Fire Marshal (Web text segment 1)
      https://ohioitsarch.transportation.ohio.gov/html/agree/agr5.html
- [S6] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 53)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=53
- [S7] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 15)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=15
- [S8] Chapter 4 – System Management - MORPC (PDF page 27)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-4-Draft.pdf#page=27

<sub>locality 4 (Central Ohio Transportation Safety Plan, Franklin County, MORPC, SS4A) · 6 documents · grounded 100% · confidence 0.69 · 123.7s</sub>

---

## Q9. What different types of local data can be combined to understand transportation safety, and what unique information does each type provide?

> **Test intent:** Tests synthesis across the GIS catalogue plus document evidence.

Note: the figures cited to [S1] are synthetic placeholder output from stub metric tools, not measured data.

To understand transportation safety in Central Ohio, various types of data need to be combined and analyzed [S9][S11]. The most comprehensive source of crash data is the ODOT Crash Data - 2023 dataset, which provides detailed records of crashes from 2023 [S5]. This data includes crash location, crash type, severity, roadway characteristics, and more (S5) [S1][S5][S8]. However, it is important to note that while this dataset offers valuable insights into crash patterns, its coverage is limited to the year 2023 [S5][S11].

For a broader understanding of traffic volumes and volumes of non-motorized users, the Central Ohio Transportation Safety Plan (COTSP) serves as a significant resource [S11]. COTSP presents information on various strategies aimed at improving data collection efforts, including partnerships with law enforcement agencies and collaborations between state and local governments (S11) [S11].

Additionally, the Central Ohio Transit Authority (COTA) plays a crucial role in providing data on transit usage and mobility trends [S11]. For instance, the annual average daily traffic (AADT) data, available through the ODOT Traffic Volume (AADT) dataset, helps estimate vehicle-miles travelled and can provide context for traffic volume analysis (S4) [S4]. While these datasets offer different perspectives, they complement each other by providing comprehensive views of transportation systems [S9][S11][S12].

Furthermore, the High Injury Network (HIN) studies conducted by the Central Ohio Engineer's Office highlight specific areas of concern based on crash frequency and severity [S1][S6][S11]. These studies identify intersections such as Renner Road & Hilliard Rome Road and Trabue Road & N. Wilson Road as high-risk zones due to frequent crashes (S8) [S8]. This localized data provides actionable insights into specific road segments requiring attention [S3][S8][S11].

The FHWA safety performance measures and AASHTO Highway Safety Manual network screening methodologies are also essential tools for identifying high-crash locations [S6][S9]. The synthetic metric tool 'crash_profile' generated by the stub analytics tool offers detailed crash profiles that include fatal, serious injury, and minor injury crashes per 100 million vehicle miles travelled (S1) [S1]. By combining this data with HIN studies and regional crash patterns, planners can gain deeper insights into the most critical safety issues affecting Central Ohio roads [S7][S9][S11].

In summary, a combination of crash data from the ODOT Crash Data - 2023, transit usage statistics from COTA, and localized HIN studies enables a more holistic understanding of transportation safety in Central Ohio [S5][S11]. Each dataset contributes unique information, enhancing our ability to address safety concerns effectively [S7][S9][S11].

**What the local evidence does not cover**
- The document does not provide specific data on the effectiveness of partnerships with law enforcement agencies or their impact on reducing traffic crashes [S11].

**Sources**

- [S1] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] ODOT Road Inventory - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Roadway_Information/Road_Inventory/MapServer/0
- [S4] ODOT Traffic Volume (AADT) - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Traffic/Traffic_Counts/MapServer/0
- [S5] ODOT Crash Data - 2023 - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Safety/2023_Crash_Locations/MapServer/0
- [S6] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26
- [S7] Ohio Triennial Highway Safety Plan FFY2024-2026 - Ohio Traffic Safety Office (ODPS) (PDF page 95)
      https://dam.assets.ohio.gov/image/upload/otso.ohio.gov/reports/OH_FY24_26_HSP.pdf#page=95
- [S8] Final Study Report (3.45 MB) (pdf) - City of Columbus (PDF page 17)
      https://ehq-production-us-california.s3.us-west-1.amazonaws.com/e4ca256838fd857b03e4ff84763c23a6992a943b/original/1772562983/77859b5554c65b12d068d499a036a9b4_231222-rtmc-mobility-study-final-report.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIA4KKNQAKIPIPQP5NM%2F20260921%2Fus-west-1%2Fs3%2Faws4_request&X-Amz-Date=20260921T173159Z&X-Amz-Expires=300&X-Amz-SignedHeaders=host&X-Amz-Signature=dc36c7cabd16a3636532da1451eb0be638c142a352c3cb27ec498119229ffcec#page=17
- [S9] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 44)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=44
- [S11] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 67)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=67
- [S12] Chapter 4 – System Management - MORPC (PDF page 8)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-4-Draft.pdf#page=8

<sub>locality 10 (COTA, COTSP, Central Ohio Transit Authority, Central Ohio Transportation Safety Plan, HIN, High Injury Network, Hilliard, ODOT, Renner Road, Trabue Road) · 10 documents · grounded 100% · confidence 0.71 · 122.8s</sub>

---

## Q10. Are there examples in Central Ohio where improving safety for one type of road user created new challenges for another, and what does the evidence show?

> **Test intent:** Trade-offs between user groups.

Note: the figures cited to [S1] are synthetic placeholder output from stub metric tools, not measured data.

The evidence shows that improvements aimed at enhancing safety for vulnerable road users (VRUs), such as pedestrians and cyclists, have sometimes led to new challenges affecting other types of road users [S7][S9][S11]. For instance, Franklin County's SS4A Safety Action Plan highlights how addressing horizontal curvature and roadside hazards correlated strongly with reducing roadway departure crashes involving fatal and serious injury crashes [S6].

In 2017-2019, the City of Columbus identified Renner Road & Hilliard Road and Trabue Road & N. Wilson Road as areas of concern due to crash frequency and severity [S8]. These intersections experienced a high number of crashes, particularly those involving pedestrians and cyclists [S1][S8]. However, these locations did not experience a high frequency of crashes involving VRUs like pedestrians and cyclists [S1]. Instead, the city observed that pedestrian and cyclist crashes were more isolated incidents spaced away from each other [S1][S8][S9].

Furthermore, the Central Ohio Transportation Safety Plan (COTSP) notes significant gaps in data collection efforts regarding important characteristics of crashes [S9]. The plan emphasizes the need to improve data collection and analysis processes to track trends effectively [S7][S9][S10]. One specific area highlighted is the improvement of crash reporting processes and the use of advanced tools for analyzing crash data [S1][S7][S9]. This suggests that while improving safety for one type of user may lead to fewer crashes involving them, it does not necessarily mean that all related issues are resolved [S1][S9]. In fact, the COTSP recognizes that more work needs to be done to ensure adequate infrastructure and facilities for non-motorized users [S9].

The City of Columbus's Final Study Report also points out that while the intersections of Renner Road & Hilliard Road and Trabue Road & N. Wilson Road were identified as areas of concern, there were no specific areas experiencing high frequency of crashes involving pedestrians and cyclists [S8]. This indicates that improvements aimed at enhancing safety for VRUs have created new challenges affecting other types of road users, such as motor vehicle drivers, who might face increased congestion or unexpected maneuvers by cyclists and pedestrians [S6][S9][S11].

In summary, the evidence shows that while improvements in safety for VRUs can reduce their risk of injury or death, they do not always eliminate challenges for other road users [S1][S6][S9]. The city must continue to address these dual challenges through comprehensive safety measures and data-driven approaches [S7][S9][S10].

**What the local evidence does not cover**
- No pedestrian volume counts exist for these corridors, so crash totals cannot be turned into a rate per crossing [S1][S8][S9].
- The Central Ohio Transportation Safety Plan notes significant gaps in data collection efforts regarding important characteristics of crashes but does not provide specific examples of what data was missing [S9].
- The City of Columbus's Final Study Report identifies areas of concern based on crash frequency and severity but does not quantify how many VRU-involved crashes were isolated incidents spaced away from each other [S1][S8][S9].

**Sources**

- [S1] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (MORPC planning area (Central Ohio), 2024)
- [S6] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26
- [S7] Ohio Triennial Highway Safety Plan FFY2024-2026 - Ohio Traffic Safety Office (ODPS) (PDF page 95)
      https://dam.assets.ohio.gov/image/upload/otso.ohio.gov/reports/OH_FY24_26_HSP.pdf#page=95
- [S8] Final Study Report (3.45 MB) (pdf) - City of Columbus (PDF page 17)
      https://ehq-production-us-california.s3.us-west-1.amazonaws.com/e4ca256838fd857b03e4ff84763c23a6992a943b/original/1772562983/77859b5554c65b12d068d499a036a9b4_231222-rtmc-mobility-study-final-report.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIA4KKNQAKIPIPQP5NM%2F20260921%2Fus-west-1%2Fs3%2Faws4_request&X-Amz-Date=20260921T173159Z&X-Amz-Expires=300&X-Amz-SignedHeaders=host&X-Amz-Signature=dc36c7cabd16a3636532da1451eb0be638c142a352c3cb27ec498119229ffcec#page=17
- [S9] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 67)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=67
- [S10] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 44)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=44
- [S11] Chapter 6 – System Development - MORPC (PDF page 3)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-6-Draft.pdf#page=3

<sub>locality 8 (COTSP, Central Ohio Transportation Safety Plan, Columbus, Franklin County, Hilliard, Renner Road, SS4A, Trabue Road) · 10 documents · grounded 100% · confidence 0.69 · 149.3s</sub>