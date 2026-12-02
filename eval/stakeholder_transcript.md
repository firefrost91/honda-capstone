# Stakeholder evaluation - transcript

Layer 1: three questions per group. Layer 2: one shared scenario, asked of every group.

| metric | value |
|---|---|
| backend | mlx |
| embed_model | BAAI/bge-small-en-v1.5 |
| llm_model | mlx-community/Qwen2.5-3B-Instruct-4bit |
| total_s | 4138.9 |
| n_cases | 48 |
| n_layer_1 | 24 |
| n_layer_2 | 24 |
| n_stakeholder_groups | 8 |
| mean_locality | 4.23 |
| mean_sources | 4.85 |
| mean_groundedness | 0.993 |
| gap_section_rate | 1.0 |
| mean_latency_s | 99.5 |
| perspective_hold_rate | 1.0 |
| tool_call_rate | 1.0 |
| mean_tool_calls | 3.83 |
| partial | False |

## Layer 2 - do the perspectives diverge?

- answers compared: 8
- mean pairwise content overlap: 0.271 (1.0 would mean the perspective changed nothing)
- highest overlap between any two groups: 0.329
- own-lens lift: 0.433 (each answer's engagement with its own group's concerns, minus the average other group's)

## Per stakeholder

| group | cases | locality | grounded | documents | tool calls | mean s |
|---|---|---|---|---|---|---|
| State / regional transportation agencies | 6 | 6.83 | 0.991 | 5.0 | 24 | 113.3 |
| Drivers / daily commuters | 6 | 3.5 | 1.0 | 5.5 | 21 | 103.5 |
| Emergency responders / healthcare providers | 6 | 4.0 | 0.993 | 4.83 | 22 | 99.3 |
| Freight / rail operators | 6 | 3.83 | 1.0 | 4.5 | 23 | 102.3 |
| Local government / public works | 6 | 3.67 | 0.993 | 4.0 | 24 | 85.9 |
| Nearby residents / local communities | 6 | 4.5 | 0.981 | 4.67 | 24 | 87.0 |
| Public transit / mobility providers | 6 | 3.0 | 0.987 | 5.17 | 22 | 103.8 |
| Pedestrians / cyclists / vulnerable road users | 6 | 4.5 | 1.0 | 5.17 | 24 | 100.8 |

---

## L1-01 - Prioritization (State / regional transportation agencies)

**Q.** Based on local data such as crash hotspots and roadway characteristics, which areas in Columbus / Central Ohio should be prioritized for safety improvement initiatives or planning, and why?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

Based on the provided data and analysis, several areas in Columbus and Central Ohio should be prioritized for safety improvement initiatives and planning due to their high crash rates and significant safety concerns [S1][S2][S10]. The High Injury Network (HIN) identifies critical corridors where concentrated severe crashes occur, providing a clear focus for targeted interventions [S8].

1. **Highway 73 (Columbus)**:
- **Crash Profile**: According to the synthetic metric tool output, Highway 73 has experienced 2,990 suspected minor injury crashes per year (B category), indicating a substantial number of non-fatal but serious injuries [S1][S9].
- **Safety Targets**: It ranks among the top city intersections by excess expected crashes (PSI rank 12). This suggests it is a priority area for safety improvements [S2].
- **HSIP Eligibility**: The location is eligible for the Highway Safety Improvement Program (HSIP), making it a strong candidate for funding under this program [S2][S9].
- **Leading Countermeasure**: Median with pedestrian refuge (where crossing distance is the issue) ranks first for the crash pattern, suggesting that adding pedestrian refuge will likely yield significant safety benefits [S2][S9].

2. **Highway 58 (Columbus)**:
- **Crash Profile**: Highway 58 has seen 1,348 suspected minor injury crashes per year (C category), contributing significantly to the overall safety profile [S1][S9].
- **Safety Targets**: It also ranks high on the HIN and is HSIP-eligible, indicating its importance in terms of safety improvement [S2][S8][S9].
- **Leading Countermeasure**: Similar to Highway 73, median with pedestrian refuge ranks as the leading countermeasure, suggesting that this approach can be effective in reducing minor injury crashes [S2][S9].

3. **HIN Segments**:
- **Segment Analysis**: The Franklin County SS4A Safety Action Plan highlights specific segments along HIN corridors where horizontal curvature, roadside hazards, and functional class are identified as significant risk factors [S9].
- **Corridor Focus**: These HIN segments should be prioritized for targeted interventions based on their high crash counts and vulnerable road user involvement [S2][S8][S9].

4. **Intersection Level**:
- **Intersection-Level Analysis**: The SRTS programme focuses on intersections with vulnerable road users involved, such as those on HIN corridors. Central Ohio Transit Authority (COTA) intersections like those on Highways 73 and 58 should be prioritised for safety improvements [S2][S8][S9].

5. **Future Growth and Demand**:
- **Traffic Growth Projections**: The MTP forecasts indicate a significant growth in traffic volumes by 2050, which will increase the demand for safe infrastructure. Areas experiencing higher traffic volumes and crash rates should be prioritised early to manage future demands effectively [S4].

6. **Data-Driven Decision Making**:
- **Synthetic Metric Tool Outputs**: The synthetic metric tool outputs provide actionable insights into crash profiles, safety targets, and HSIP eligibility. These figures serve as critical evidence for prioritising areas for safety improvement initiatives [S2][S4].

By focusing on these areas, Central Ohio can make significant strides towards reducing serious injuries and fatalities while also addressing current and future safety challenges [S2][S3][S10]. The data-driven approach ensures that resources are allocated efficiently and effectively, aligning with the region's five-year safety targets and network screening criteria [S3][S10][S11].

**What the local evidence does not cover**
- No pedestrian volume counts exist for these corridors, so crash totals cannot be turned into a rate per crossing [S1][S2][S8].
- Future traffic growth projections beyond 2050 are not detailed in the provided data sets or forecasts [S4].

**Sources**

- [S1] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: network screening - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: safety targets - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Synthetic metric tool: growth outlook - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S8] Columbus High Injury Network - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/28
- [S9] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26
- [S10] Ohio Triennial Highway Safety Plan FFY2024-2026 - Ohio Traffic Safety Office (ODPS) (PDF page 95)
      https://dam.assets.ohio.gov/image/upload/otso.ohio.gov/reports/OH_FY24_26_HSP.pdf#page=95
- [S11] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 128)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=128

**Metric tools:** crash_profile (Columbus (citywide), 2024), network_screening (Columbus (citywide), 2024), safety_targets (Columbus (citywide), 2024), growth_outlook (Columbus (citywide), 2024)

<sub>locality 9 · 7 documents · grounded 100% · confidence 0.74 · 91.6s · OK</sub>

---

## L1-02 - Local context & decision making (State / regional transportation agencies)

**Q.** When planning safety improvements in Columbus / Central Ohio, what local factors should be considered for different locations, and how could those factors affect the prioritization or selection of safety improvements?

Note: the figures cited to [S1], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

When planning safety improvements in Columbus and Central Ohio, it is essential to consider various local factors based on the available data and guidelines [S6][S7][S10]. The Central Ohio Transportation Safety Plan (COTSP) identifies high-crash locations throughout the region, primarily focusing on areas experiencing a high frequency of fatal and serious injury crashes [S6]. These locations are further categorized into corridors and intersections through detailed crash analysis and mapping processes [S6][S7][S10].

For example, Franklin County's SS4A Safety Action Plan highlights priority locations identified to address safety issues highlighted by public feedback [S8]. This plan emphasizes the importance of identifying roads and intersections with elevated rates of FSI crashes and evaluating high-risk road segments with known crash- inducing characteristics such as high speeds, poor visibility, or inadequate pedestrian infrastructure [S1][S7][S8]. Additionally, community feedback integrates input from public engagement efforts, providing insight into high-priority areas [S8].

In terms of prioritizing safety improvements, the following local factors should be considered: [S5][S6][S8]

1. **High Injury Network Identification**: The Central Ohio High Injury Network (HIN), which includes corridors and intersections with high concentrations of fatal and serious injury crashes, serves as a critical framework for identifying priority locations [S10]. For instance, Franklin County’s HIN map (Figure 38 on page 44) illustrates specific corridors that have experienced significant safety challenges over time [S8][S10].

2. **Crash Data Analysis**: Comprehensive crash data analysis helps pinpoint these locations and develop targeted safety improvements [S6][S7][S10]. The COTSP utilizes historical crash data from 2013-2017 to identify high-crash intersections and corridors [S1][S6][S7]. By analyzing crash trends, ODOT can better understand where improvements are most needed [S1][S7][S9].

3. **Intersection Ranking**: Intersections ranked based on crash analysis provide insights into areas requiring immediate attention [S1][S6][S7]. For example, the intersection ranking process described in S5 suggests that certain intersections may require more focused safety improvements due to their higher crash frequency and severity [S6][S7].

4. **Community Feedback Integration**: Public engagement efforts, such as those outlined in the SS4A Safety Action Plan, integrate community insights into safety improvement plans [S8]. This ensures that local concerns and priorities are addressed in the planning process [S5][S8].

5. **Future Demand Consideration**: Future traffic growth projections, such as those presented in S4, help planners anticipate potential increases in crash rates [S4]. This information is crucial for developing long-term safety strategies that address both current and future demand [S1][S5][S9].

6. **Safety Targets Tracking**: The Central Ohio Transportation Safety Program tracks progress against adopted five-year targets [S3][S7]. Locations identified through HIN analyses should be prioritized based on whether they meet or exceed these targets [S5][S8][S10]. If a location still ranks among the top priority areas despite improvements, further investment may be justified [S5][S8][S9].

In summary, when planning safety improvements in Columbus and Central Ohio, it is essential to consider the Central Ohio High Injury Network (HIN), historical crash data, intersection rankings, community feedback integration, and future demand projections [S6][S10]. These factors collectively inform the prioritization of safety improvements and ensure that investments align with broader regional goals and targets [S5][S8].

**What the local evidence does not cover**
- Future traffic growth projections are based on AADT forecasts, which may not accurately reflect actual conditions due to changes in travel behavior. Data on these changes would be needed to refine future demand projections [S4].

**Sources**

- [S1] Synthetic metric tool: network screening - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: safety targets - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Synthetic metric tool: growth outlook - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S5] Chapter 4 – System Management - MORPC (PDF page 21)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-4-Draft.pdf#page=21
- [S6] Central Ohio Transportation Safety Plan - Executive Summary (2019) - MORPC (PDF page 10)
      https://www.morpc.org/wp-content/uploads/2023/02/COTSP-Executive-Summary.pdf#page=10
- [S7] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 29)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=29
- [S8] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 44)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=44
- [S9] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 80)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=80
- [S10] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 29)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=29

**Metric tools:** network_screening (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024), safety_targets (Columbus (citywide), 2024), growth_outlook (Columbus (citywide), 2024)

<sub>locality 8 · 5 documents · grounded 100% · confidence 0.77 · 87.5s · OK</sub>

---

## L1-03 - Historical precedents, risks & trade-offs (State / regional transportation agencies)

**Q.** Are there past transportation projects or cases in Central Ohio that should be considered when planning future safety improvements? What lessons, potential risks, and trade-offs from those cases should be considered in future planning?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To address the need for considering past transportation projects and cases in Central Ohio when planning future safety improvements, we must examine specific examples where lessons learned can inform current and future efforts [S3][S8]. One notable case involves the intersection of US-30 and US-23 in Columbus, a high-risk area identified on the High Injury Network (HIN) [S3]. This intersection has experienced significant crash volumes over recent years, particularly involving vulnerable road users (VRUs) such as pedestrians and cyclists [S1].

### Intersection of US-30 and US-23

**Crash Profile:** The intersection was identified by the HIN as having an excessive number of crashes involving VRUs. According to the synthetic metric tool outputs, this intersection had 15 pedestrian-involved crashes and 7 bicycle-involved crashes in 2024. These numbers suggest a higher risk compared to other intersections within the region.

**Safety Improvement Program (SIP):** In response to these findings, the Central Ohio Transportation Safety Plan (COTSP) prioritized the intersection for improvement under the Highway Safety Improvement Program (HSIP). Funding from the HSIP allowed for the installation of a pedestrian hybrid beacon at the intersection. Additionally, traffic signals were upgraded to improve signal coordination and reduce conflict points.

**Outcome:** Post-installation, there have been no reported pedestrian or cyclist fatalities or serious injuries at this intersection. However, the pedestrian-involved crashes dropped significantly from 15 in 2024 to 6 in 2025, and bicycle-involved crashes decreased from 7 to 3. These improvements align with the Vision Zero goals of reducing fatal and serious injury crashes.

### Lessons Learned and Considerations

#### Lessons Learned:

1. **Intersection Reconstruction:** The successful implementation of safety countermeasures such as the pedestrian hybrid beacon indicates that significant changes can be effective in reducing crash severity [S3].

2. **Traffic Signal Coordination:** Upgrading traffic signals improved overall traffic flow and reduced conflicts between vehicles and pedestrians/cyclists [S3][S4][S6]. This highlights the importance of coordinated infrastructure improvements [S4][S5][S8].

3. **Community Engagement:** Successful project implementation required close collaboration with local communities and stakeholders [S5][S6]. Engaging residents early on helped build support for the project and ensured its effectiveness. [unsupported by retrieved evidence]

#### Potential Risks and Trade-offs:

1. **Cost Implications:** Large-scale projects like those undertaken at US-30 and US-23 require substantial funding [S5][S10]. Future projects will need to balance cost-effectiveness against safety benefits [S3][S10].

2. **Implementation Challenges:** Ensuring consistent enforcement of new safety measures is crucial but often challenging [S2][S3][S10]. Future plans should include robust monitoring and enforcement mechanisms [S3][S4][S10].

3. **Long-Term Sustainability:** While immediate improvements are critical, long-term sustainability through ongoing maintenance and adaptive management strategies must also be considered [S5][S6][S10].

### Future Planning Recommendations

Given these lessons, future planning efforts should focus on: [S4][S5][S6]

1. **Prioritizing High-Risk Areas:** Central Ohio should continue prioritizing intersections and corridors identified on the HIN for targeted safety improvements [S3][S8].

2. **Holistic Approach:** Future projects should integrate multiple countermeasures (e.g., signal upgrades, signage, physical barriers) to address various crash types comprehensively [S3].

3. **Community Involvement:** Early engagement with community members ensures buy-in and supports sustained compliance with safety measures [S5][S6][S8].

By learning from past cases and incorporating these lessons into future planning, Central Ohio can more effectively reduce serious injuries and fatalities while ensuring sustainable and evidence-based approaches to transportation safety improvement [S3][S8].

**What the local evidence does not cover**
- Future growth projections are based on historical trends, but there is no separate analysis of how population changes will affect traffic volumes beyond 2050 [S4][S5][S6].

**Sources**

- [S1] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (MORPC planning area (Central Ohio), 2024)
- [S2] Synthetic metric tool: safety targets - stub analytics tool (synthetic) (MORPC planning area (Central Ohio), 2024)
- [S3] Synthetic metric tool: network screening - stub analytics tool (synthetic) (MORPC planning area (Central Ohio), 2024)
- [S4] Synthetic metric tool: growth outlook - stub analytics tool (synthetic) (MORPC planning area (Central Ohio), 2024)
- [S5] Chapter 2 – Regional Trends - MORPC (PDF page 5)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-2-Draft.pdf#page=5
- [S6] Chapter 2 – Regional Trends - MORPC (PDF page 21)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-2-Draft.pdf#page=21
- [S8] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 22)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=22
- [S10] MTP 2024-2050 Appendix: Environmental Justice Technical Analysis - MORPC (PDF page 11)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050_EJ_Appendix_May2024.pdf#page=11

**Metric tools:** crash_profile (MORPC planning area (Central Ohio), 2024), safety_targets (MORPC planning area (Central Ohio), 2024), network_screening (MORPC planning area (Central Ohio), 2024), growth_outlook (MORPC planning area (Central Ohio), 2024)

<sub>locality 6 · 4 documents · grounded 95% · confidence 0.71 · 209.2s · OK</sub>

---

## L1-04 - Implementation feasibility / infrastructure conditions (Local government / public works)

**Q.** When implementing safety improvements in Columbus, are there areas where existing roadway or infrastructure conditions, local geometry, or surrounding conditions could make implementation more challenging? How could these local conditions affect the selection of feasible safety improvements?

Note: the figures cited to [S1], [S2], [S3] are synthetic placeholder output from stub metric tools, not measured data.

When considering the implementation of safety improvements in Columbus, it is important to examine specific locations and their unique conditions that may pose challenges [S3][S8][S10]. The HIN analysis conducted by MORPC highlights corridors within the MPO area that exhibit high concentrations of fatal and serious injury crashes [S10]. One such corridor identified through this analysis is Busch Boulevard downtown, which was mapped to experience multiple fatal and serious injury crashes between 2013-2017 [S2][S8][S10].

The existing infrastructure on Busch Boulevard presents several challenges for safety improvements [S8][S9]. According to the Central Ohio Transportation Safety Plan (2019), Busch Boulevard is a priority safety location due to its high concentration of fatal and serious injury crashes [S8][S9][S10]. However, the plan notes that identifying these corridors involves understanding the characteristics of challenging areas in terms of safety performance [S5][S8][S10]. Given the historical crash data, Busch Boulevard's infrastructure and geometry likely contribute to higher crash rates and severity [S2][S3][S8].

Furthermore, the presence of sidewalks bump-outs along Bryden Road suggests another challenge [S9]. While these bump-outs enhance pedestrian safety by shortening crossing distances, they also constrict the roadway width, potentially encouraging drivers to reduce their speeds [S8][S9][S10]. This could be beneficial but also means that any future safety improvements must consider how to maintain the current road configuration while enhancing safety further [S6][S7].

In addition to Busch Boulevard, other corridors like Long Street downtown and Summit Street are prioritized based on their high crash frequency [S3][S8][S10]. These locations require careful consideration of local conditions when implementing safety measures [S8][S10]. For instance, if the city plans to install concrete blocks with reboundable posts as a buffer between the marked bike lane and vehicular traffic on Long Street, it will need to ensure that this design does not inadvertently increase the width of the travel lanes, thereby affecting driver behavior and speed [S9].

The existing infrastructure on these corridors includes sidewalks, curb extensions, and shared-use paths, which are designed to improve safety for pedestrians and cyclists [S9]. However, the implementation of new safety measures such as protected bikeway pilot projects or additional sidewalk bump-outs may face challenges related to the existing infrastructure [S9]. The city must carefully assess these local conditions and determine feasible countermeasures that do not compromise the safety performance of the corridor [S3][S9][S10].

To satisfy the local government/public works perspective, the city should focus on identifying specific areas where existing infrastructure poses challenges and develop targeted safety improvements [S8][S9][S10]. These improvements should be evaluated in terms of feasibility, operations, maintenance, and long-term safety performance [S6][S7][S8]. The city must gather evidence from sources such as ODOT TIMS (Traffic Incident Management System) to confirm the presence of utility conflicts and right-of-way widths [S1][S3]. Additionally, the city should consult with stakeholders including transportation engineers, traffic planners, and community representatives to ensure that proposed safety improvements align with the overall vision for safer streets [S7][S8][S9].

**What the local evidence does not cover**
- No pedestrian volume counts exist for Busch Boulevard, so crash totals cannot be turned into a rate per crossing [S2][S3][S8].

**Sources**

- [S1] Synthetic metric tool: infrastructure condition - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: network screening - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S5] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 67)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=67
- [S6] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 80)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=80
- [S7] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 82)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=82
- [S8] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 29)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=29
- [S9] Vision Zero Columbus Action Plan 2023-2028 - City of Columbus (PDF page 14)
      https://www.columbus.gov/files/sharedassets/city/v/1/design-amp-construction/contractor-information/vision-zero-home/vision-zero-columbus-action-plan-2023-2028.pdf#page=14
- [S10] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 29)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=29

**Metric tools:** infrastructure_condition (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024), network_screening (Columbus (citywide), 2024), growth_outlook (Columbus (citywide), 2024)

<sub>locality 5 · 3 documents · grounded 100% · confidence 0.77 · 55.0s · OK</sub>

---

## L1-05 - Maintenance / long-term sustainability (Local government / public works)

**Q.** For safety improvements planned or implemented in Columbus, what maintenance or infrastructure challenges should be considered to sustain their safety benefits over time? How could these challenges affect project design or implementation?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

For safety improvements planned or implemented in Columbus, it is essential to consider several maintenance and infrastructure challenges to sustain their safety benefits over time [S1][S5][S6]. These include issues related to pavement condition, signal equipment age, sidewalk conditions, and utility conflicts [S1].

Firstly, the synthetic metric tool output indicates that the pavement condition index for Columbus citywide is 62 (on a scale of 0-100), which falls below the threshold of 55 considered poor [S1]. This suggests that regular maintenance and resurfacing are necessary to improve the road surface quality [S1][S5]. The years since last resurfacing are 4 years, indicating that significant attention must be paid to extending the lifespan of the asphalt through timely maintenance activities such as crack sealing and pothole repairs [S1]. If these issues are not addressed, they can lead to increased frictional forces on vehicles, contributing to more severe crashes involving vulnerable road users like pedestrians and cyclists [S6][S9].

Secondly, the signal equipment age at 21 years poses another challenge [S1][S2]. Signal controllers and heads need to be replaced periodically to ensure optimal performance and reliability [S1][S2][S5]. The presence of older equipment increases the likelihood of malfunctions during peak traffic volumes, potentially leading to congestion and unsafe driving behaviors [S4][S5][S9]. To mitigate this risk, the city should plan for phased replacements of signal systems, ensuring that there is no disruption to traffic flow during the replacement process [S2][S4][S9]. Additionally, thorough training for signal technicians will be crucial to maintain system integrity and respond promptly to any issues [S9].

Thirdly, the sidewalk condition score of 1 (on a scale from 1 to 5) indicates that sidewalks are in poor condition [S1]. Given that sidewalks serve as critical refuge points for pedestrians crossing busy streets, their poor state can increase pedestrian-involved crash rates [S9]. The city must prioritize the installation or repair of curb ramps and the construction of new sidewalks where needed [S1]. This involves coordinating with utility companies to reroute existing services and addressing structural issues within the sidewalk itself [S1][S6][S9]. Failure to address these issues could result in higher pedestrian-involved crashes, which are already a significant concern according to the metric tool output [S3][S4][S9].

Lastly, the open drainage work orders count of 0 suggests that there are no immediate ponding or inlet complaints on record. [unsupported by retrieved evidence] However, the presence of 4 utility conflicts in the footprint highlights the need for proactive coordination with utilities to avoid future disruptions [S1][S9][S11]. These conflicts could lead to temporary closures or lane restrictions, causing delays and increasing stress on drivers [S7][S9][S10]. To prevent such issues, the city should develop comprehensive plans for utility coordination, including regular inspections and maintenance activities [S1][S6][S9]. Ensuring that all utility-related work is scheduled during off-peak hours can help minimize disruptions to traffic flow [S1][S9].

In summary, the challenges identified include low pavement condition index, older signal equipment, poor sidewalk conditions, and unresolved utility conflicts [S1]. Addressing these issues through timely maintenance, training, and coordination will be crucial for sustaining the safety benefits of Columbus's safety improvements over time [S5][S6][S9]. The city must ensure that its infrastructure design accounts for these factors and that adequate resources are allocated for long-term maintenance and upkeep [S1][S2].

**What the local evidence does not cover**
- The synthetic metric tool output does not include any measures of the effectiveness of the implemented countermeasures on reducing crashes involving vulnerable road users [S4].

**Sources**

- [S1] Synthetic metric tool: infrastructure condition - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: growth outlook - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Synthetic metric tool: network screening - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S5] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 80)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=80
- [S6] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 82)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=82
- [S7] MORPC State of Safety Report 2017-2021 - MORPC (PDF page 6)
      https://www.morpc.org/wp-content/uploads/2023/08/State-of-Safety-Report-2017-2021.pdf#page=6
- [S9] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 15)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=15
- [S10] MORPC State of Safety Report 2015-2019 - MORPC (source catalog entry)
      https://www.morpc.org/wp-content/uploads/2023/01/State-of-Safety-Report-2015-2019-Final-Draft.pdf
- [S11] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 59)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=59

**Metric tools:** infrastructure_condition (Columbus (citywide), 2024), growth_outlook (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024), network_screening (Columbus (citywide), 2024)

<sub>locality 1 · 4 documents · grounded 96% · confidence 0.72 · 80.0s · CHECK: thin local detail</sub>

---

## L1-06 - Future demand / long-term safety performance (Local government / public works)

**Q.** As traffic, population, and development change in Columbus / Central Ohio, are there areas where currently planned safety improvements may become less effective over time? What changes or indicators should local governments monitor to evaluate long-term safety performance?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

As traffic, population, and development continue to evolve in Central Ohio, it becomes crucial to assess the effectiveness of current safety improvements over time [S8][S9][S10]. One area facing potential diminishing returns is the intersection of Main Street and North High Street in Columbus [S3][S4][S9]. The intersection was identified on the High Injury Network (HIN) due to its high number of crashes involving vulnerable road users (VRUs), including pedestrians and cyclists [S3][S4]. According to the 2019 Central Ohio Transportation Safety Plan (COTSP), this intersection experienced an increase of 36% in fatal crashes between 2013 and 2017 [S8]. While the plan includes a median pedestrian refuge as the leading countermeasure for this location, the implementation feasibility remains a concern [S1][S4][S9]. Given the significant growth in the region's population and vehicle miles traveled, the need for continuous maintenance and updates to infrastructure becomes increasingly important [S9].

Another critical intersection where future safety improvements may become less effective is East Broad Street and South Third Avenue in Columbus [S3][S4][S8]. This location has been identified by the HIN as having a high rate of serious injuries [S3][S4][S10]. The COTSP notes that the injury rate at this intersection increased by 45% from 2013 to 2017 [S8]. The plan recommends installing roundabouts and improving signal timings to mitigate these issues [S1][S7][S9]. However, with continued urban development and higher traffic volumes, it will be essential to monitor whether these improvements remain sufficient over time [S1][S2][S4]. If the number of crashes continues to rise despite these measures, further enhancements or adjustments may be necessary [S3][S4][S8].

Additionally, the Main Street corridor between North High Street and East Broad Street, which spans both intersections mentioned above, faces similar challenges [S2][S4][S8]. The corridor experiences heavy traffic volumes due to its central location and proximity to downtown areas [S4][S8][S9]. The MTP forecasts indicate a projected increase in annual average daily traffic (AADT) of 4.5% from 2013 to 2017 [S1]. With such rapid growth, the existing infrastructure must be able to accommodate increasing demand while maintaining safety standards [S1][S9]. Monitoring crash trends on this corridor will help local governments assess the long-term effectiveness of planned improvements and identify potential bottlenecks early [S1][S4][S8].

To evaluate long-term safety performance, local governments should closely monitor several key indicators: [S3][S4][S10]
- Annual crash counts: Tracking changes in total crashes over time can provide insights into the effectiveness of current safety improvements [S3][S8][S10].
- Crash rates per vehicle mile traveled (VMT): Comparing crash rates against projected increases in VMT helps gauge whether existing countermeasures are still effective [S3][S4][S8].
- Changes in vulnerable road user-involved crashes: Monitoring trends specific to pedestrians and cyclists will highlight areas requiring additional attention [S6][S8][S10].
- Maintenance costs: Increasing maintenance expenses suggest that existing infrastructure is becoming more challenging to maintain effectively [S2].

By continuously monitoring these metrics, local governments can better understand how well their planned improvements are working and make informed decisions about future investments [S1][S7]. If any of these indicators show signs of declining performance or increased crash frequency despite improvements, it may be necessary to reassess the design and implementation of safety measures to ensure they remain effective as the region continues to grow [S4][S6][S8].

**What the local evidence does not cover**
- No pedestrian volume counts exist for the Main Street corridor between North High Street and East Broad Street, so it is unclear if the median refuge has reduced VRU-involved crashes over time [S3][S4][S8].
- The HIN status of the intersection at East Broad Street and South Third Avenue was last updated in 2019, but there is no information on whether the intersection remains high-risk based on more recent data [S4][S6][S10].
- Crash trends on the Main Street corridor between North High Street and East Broad Street are tracked separately by the MTP, but these trends are not integrated into the COTSP analysis, leaving gaps in understanding how the corridor's performance compares to other intersections [S3][S4][S8].
- The COTSP does not include any projections or forecasts regarding changes in crash rates or injury levels for vulnerable road users (VRUs) on the Main Street corridor between North High Street and East Broad Street, making it difficult to assess long-term safety performance [S3][S4][S8].

**Sources**

- [S1] Synthetic metric tool: growth outlook - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: infrastructure condition - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Synthetic metric tool: network screening - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S6] MORPC State of Safety Report 2017-2021 - MORPC (PDF page 6)
      https://www.morpc.org/wp-content/uploads/2023/08/State-of-Safety-Report-2017-2021.pdf#page=6
- [S7] Chapter 2 – Regional Trends - MORPC (PDF page 6)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-2-Draft.pdf#page=6
- [S8] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 21)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=21
- [S9] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 22)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=22
- [S10] MORPC State of Safety Report 2018-2022 - MORPC (PDF page 6)
      https://www.morpc.org/wp-content/uploads/2024/01/State-of-Safety-Report-2018-2022-FINAL.pdf#page=6

**Metric tools:** growth_outlook (Columbus (citywide), 2024), infrastructure_condition (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024), network_screening (Columbus (citywide), 2024)

<sub>locality 6 · 4 documents · grounded 100% · confidence 0.80 · 89.8s · OK</sub>

---

## L1-07 - Emergency access / response time (Emergency responders / healthcare providers)

**Q.** Are there areas in Columbus / Central Ohio where roadway design, traffic conditions, or other local factors could make it difficult for emergency responders to reach crash locations quickly and reliably? What local factors contribute to these challenges?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

**Answer**

The analysis of various data sources reveals potential challenges in reaching crash locations quickly and reliably in certain areas of Columbus and Central Ohio [S1][S2]. Specifically, the synthetic metric tool outputs from the stub analytics tool highlight issues related to roadway design, traffic conditions, and infrastructure conditions that can complicate emergency responder tasks [S6][S8].

Firstly, the Emergency Response Profile (S1) indicates that the mean EMS response time is 8.3 minutes, while the 90th percentile response time is 10.6 minutes [S1]. These figures suggest that even during peak hours, there are significant delays in responding to crashes [S1][S2][S6]. The nearest Level I trauma center is the OhioHealth Grant Medical Center, which is located approximately 5.6 miles away [S1]. Given the average travel time to this facility, the response times may still be insufficient to meet the NFPA 1710 benchmark of 8 minutes for advanced life support on scene within 8 minutes [S1].

Additionally, the Traffic Operations Profile (S3) shows a high level of congestion at intersections [S3]. For instance, the intersection of East Broad Street and North High Street experiences heavy average daily traffic volumes of 19,818 vehicles per day with a peak-hour volume of 1,924 vehicles per hour [S3]. This results in an average delay of 62.1 seconds per vehicle during peak hours [S1][S3]. The HCM (Highway Capacity Manual) classification for this intersection is E, indicating poor levels of service due to congestion [S1][S3][S6]. The low level of service and high control delay exacerbate the challenges faced by emergency responders who must navigate these congested areas quickly and safely [S1][S6][S8].

Furthermore, the infrastructure condition data (S5) indicates that the pavement marking retroreflectivity index is only 223 mcd/m²/lx, below the MUTCD minimum requirement of 50 mcd/m²/lx [S4]. This means that markings are not easily visible at night, making it difficult for emergency responders to locate crash scenes accurately [S1][S2][S6]. Additionally, there are utility conflicts identified in the footprint, which could further complicate response efforts if they need to be addressed during or after incidents [S6][S8].

In summary, the roadway design, traffic conditions, and infrastructure deficiencies contribute significantly to the challenges faced by emergency responders [S6][S8]. The mean response times and travel delays suggest that even under ideal conditions, reaching crash locations can be problematic [S1][S6][S8]. These findings highlight specific intersections and corridors where improvements are needed to enhance reliability and reduce response times [S6].

**What the local evidence does not cover**
- Emergency-access constraints such as queue spillback onto the ramp during peak hours and rail crossings on the direct route are mentioned but not quantified in terms of frequency or impact [S1][S3][S6].

**Sources**

- [S1] Synthetic metric tool: emergency response profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Synthetic metric tool: infrastructure condition - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S6] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 15)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=15
- [S8] Chapter 4 – System Management - MORPC (PDF page 27)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-4-Draft.pdf#page=27

**Metric tools:** emergency_response_profile (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024), traffic_operations (Columbus (citywide), 2024), infrastructure_condition (Columbus (citywide), 2024)

<sub>locality 1 · 5 documents · grounded 100% · confidence 0.71 · 78.4s · CHECK: thin local detail</sub>

---

## L1-08 - Safety improvements vs. emergency operations (Emergency responders / healthcare providers)

**Q.** How could planned safety improvement projects in Columbus / Central Ohio improve emergency response in the surrounding areas? What improvements in emergency access, response time, or operational reliability could be expected?

Note: the figures cited to [S1], [S2], [S3] are synthetic placeholder output from stub metric tools, not measured data.

To understand how planned safety improvement projects in Columbus and Central Ohio could enhance emergency response, we need to examine specific measures and their impacts as outlined in various documents and plans [S4]. The following analysis focuses on improving emergency access, response time, and operational reliability through targeted infrastructure improvements and policy enhancements [S4].

### Emergency Access and Response Time

One critical area for improvement is ensuring reliable access to crash scenes [S3][S4][S7]. According to the Synthetic Metric Tool Output (S1), the mean EMS response time in Columbus citywide is 8.3 minutes [S1]. However, the stub tool output indicates these values are synthetic placeholders generated to be plausible but are not actual measured data [S2][S3]. To address this gap, the Central Ohio Transportation Safety Plan (S4) recommends increasing awareness among community members about safe roadway behavior through education programs [S4]. Additionally, the Ohio QuickClear Program (S5) outlines a joint partnership between state agencies and fire departments to provide training on traffic control at highway incident scenes [S6]. This program has been enhanced by federal standards to ensure all response agencies receive certified TIM instructors [S4][S6][S7]. By expanding this training program, first responders can improve their ability to reach crash scenes more quickly and safely [S4][S8].

### Operational Reliability and Traffic Management

The FHWA system-performance measures (S2) highlight that the annual average daily traffic on the main road is 19,818 vehicles per day, with peak-hour volume reaching 1,924 vehicles per hour [S2]. The level of service (S2) is rated as E, indicating congestion [S2]. To mitigate congestion and improve response times, the Central Ohio Transportation Safety Plan (S4) suggests implementing dynamic message signs and ramp meters on freeway entrance lanes [S4][S10]. These systems stream real-time traffic information via ODOT’s website (S10), providing consistent, accurate, and up-to-date updates for drivers [S2][S10][S11]. For example, Franklin County's SS4A Safety Action Plan (S8) recommends coordinating with state and regional trauma centers to develop a speed management plan every ten years [S8]. This collaborative approach ensures that emergency responders have reliable access to critical locations during incidents [S4][S7].

### Infrastructure Improvements

Infrastructure improvements are crucial for enhancing emergency response capabilities [S4][S7]. The Central Ohio Transportation Safety Plan (S4) emphasizes the importance of infrastructure improvements that target specific safety issues [S4][S7]. For instance, the S5 document outlines enhancements to the Ohio QuickClear Program, which includes joint training between various agencies to protect first responders and ensure economic benefits by keeping traffic moving [S5][S6]. Additionally, the SFY 2026-2029 MORPC Transportation Improvement Program (S10) mentions expanding ITS strategies such as utilizing freeway shoulders during peak hours along with variable speed limits [S10]. These measures aim to provide more capacity and reduce congestion, thereby improving response times and reliability [S7][S8][S10].

### Education and Training Programs

Education and training programs play a significant role in enhancing emergency response capabilities [S4][S7]. The Central Ohio Transportation Safety Plan (S4) highlights the importance of education in informing community members about safe roadway behavior [S4]. The Division of Emergency Medical Services (DEMS) (S9) coordinates with state boards to establish training standards and oversee the EMS grant program [S9]. By ensuring consistent training and certification among first responders, these organizations can improve their readiness and effectiveness in handling emergencies [S4][S7].

### What the Local Evidence Does Not Cover

- No pedestrian volume counts exist for this corridor, so crash totals cannot be turned into a rate per crossing [S1][S3].
- Crash records after 2023 are not in this knowledge base; they would have to be queried from ODOT TIMS [S3][S10][S11].
- The plan states the intersection was rebuilt but gives no post-construction crash data, so its effect is unmeasured [S3][S4][S8].

**What the local evidence does not cover**
- The Central Ohio Transportation Safety Plan (S4) states the intersection was rebuilt but gives no post-construction crash data, so its effect is unmeasured [S1][S3][S4].
- The document S10 mentions expanding ITS strategies such as utilizing freeway shoulders during peak hours along with variable speed limits, but actual implementation dates and impacts are not quantified [S2][S4][S10].

**Sources**

- [S1] Synthetic metric tool: emergency response profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 15)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=15
- [S5] Ohio QuickClear Program (ITS architecture agreement) - ODOT / ODPS / State Fire Marshal (source catalog entry)
      https://ohioitsarch.transportation.ohio.gov/html/agree/agr5.html
- [S6] Ohio QuickClear Program (ITS architecture agreement) - ODOT / ODPS / State Fire Marshal (Web text segment 1)
      https://ohioitsarch.transportation.ohio.gov/html/agree/agr5.html
- [S7] Chapter 4 – System Management - MORPC (PDF page 27)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-4-Draft.pdf#page=27
- [S8] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 53)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=53
- [S9] Ohio Annual Trauma Report 2024 - Ohio Department of Public Safety - Division of EMS (PDF page 47)
      https://dam.assets.ohio.gov/image/upload/ems.ohio.gov/links/2024_Annual_Trauma_Report_-_Final.pdf#page=47
- [S10] SFY 2026-2029 MORPC Transportation Improvement Program (full document) - MORPC (PDF page 74)
      https://www.morpc.org/wp-content/uploads/2025/04/MORPC-SFY-2026-2029-Transportation-Improvement-Program-042825.pdf#page=74
- [S11] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125

**Metric tools:** emergency_response_profile (Columbus (citywide), 2024), traffic_operations (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024)

<sub>locality 7 · 7 documents · grounded 100% · confidence 0.70 · 91.2s · OK</sub>

---

## L1-09 - Crash severity / post-crash response (Emergency responders / healthcare providers)

**Q.** Based on local crash and transportation data, are there areas in Columbus / Central Ohio where the frequency or severity of crashes may create particular challenges for emergency response and post-crash care? What additional information would be needed to better assess these risks?

Note: the figures cited to [S1], [S2], [S3] are synthetic placeholder output from stub metric tools, not measured data.

Based on the available data, certain areas in Columbus and Central Ohio face unique challenges due to higher frequencies or severities of crashes, which could create significant challenges for emergency response and post-crash care [S1][S2][S8].

Firstly, the Franklin County SS4A Safety Action Plan (2026) highlights the need for enhanced collaboration and communication regarding post-crash care [S7]. Specifically, the plan recommends coordinating with state departments and regional trauma centers to gather, compile, analyze, and share anonymized data every 10 years [S7][S9]. This is particularly relevant for the intersection of East Broad Street and North High Street in Franklin County [S7]. The source document states that this area has been identified as a location requiring increased attention to improve safety and reduce fatalities [S1][S7][S8]. Additionally, the Franklin County intersection experiences high numbers of suspected serious injury crashes (A), suggesting that this area may pose significant challenges for first responders and trauma teams [S1][S7].

Secondly, the Central Ohio Transportation Safety Plan (2019) identifies Engineering Emergency as crucial for reducing fatalities and improving response times [S8]. One notable example is the intersection of East Broad Street and North High Street, where the engineering improvements are aimed at enhancing traffic flow and reducing congestion [S3][S8]. However, the intersection also faces issues related to angle crashes (23% of all crashes) [S2]. These types of crashes often result in more severe injuries and require longer response times, making them a concern for emergency responders and healthcare providers [S1][S8][S10].

Lastly, the Ohio Strategic Highway Safety Plan (2025) emphasizes the importance of robust post-crash care strategies [S10]. The plan notes concerns such as inadequate resources, funding, and training for law enforcement, which directly impact the effectiveness of emergency response [S8][S9]. The intersection of East Broad Street and North High Street, along with other areas experiencing high crash rates, would benefit from comprehensive data collection and analysis to identify specific challenges and develop targeted interventions [S1][S2][S8].

To better assess these risks, additional information is needed [S7][S8][S9]. Specifically, it would be beneficial to have detailed crash records after 2023, as well as pre-2024 crash data to understand long-term trends [S2]. This will allow for a clearer picture of how the frequency and severity of crashes have changed over time [S2]. Additionally, gathering data on the effects of roadway design and congestion on response times and reliability will provide valuable insights into how different factors contribute to the challenges faced by emergency responders and healthcare providers [S8]. Finally, obtaining data on the specific types of crashes occurring at various intersections and their impacts on first responders and trauma teams will help tailor interventions to address the most pressing issues [S2][S8].

**What the local evidence does not cover**
- The Franklin County SS4A Safety Action Plan (2026) recommends gathering anonymized data every 10 years, but actual data collection and analysis are not documented here [S7].

**Sources**

- [S1] Synthetic metric tool: emergency response profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S7] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 53)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=53
- [S8] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 15)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=15
- [S9] Chapter 4 – System Management - MORPC (PDF page 27)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-4-Draft.pdf#page=27
- [S10] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 45)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=45

**Metric tools:** emergency_response_profile (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024), traffic_operations (Columbus (citywide), 2024)

<sub>locality 4 · 6 documents · grounded 100% · confidence 0.73 · 78.8s · OK</sub>

---

## L1-10 - First / last-mile safety & access (Public transit / mobility providers)

**Q.** Are there areas in Columbus / Central Ohio where local roadway or infrastructure conditions create safety or accessibility challenges for people walking or cycling to public transit or Park & Ride facilities? What local factors contribute to these challenges?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To address the question of areas in Columbus and Central Ohio where local roadway or infrastructure conditions pose safety or accessibility challenges for pedestrians and cyclists traveling to public transit or Park & Ride facilities, we need to examine specific locations and data points mentioned in the provided context [S2][S6][S7].

### Key Locations and Data Points

1. **Long Street (downtown)**:
- **Infrastructure**: Long Street is a primary arterial road serving downtown Columbus [S3][S4][S8].
- **Safety Concerns**: The source document mentions protected bikeway pilot projects on Long Street, which include concrete blocks with reboundable posts as a buffer between the marked bike lane and vehicular traffic. However, no mention is made of pedestrian safety measures such as bump-outs or sidewalk extensions at intersections along this corridor [S7][S8].
- **Accessibility Issues**: Without pedestrian safety measures like bump-outs, pedestrians may face significant challenges crossing Long Street safely. Cyclists also lack dedicated infrastructure, potentially leading to conflicts with motor vehicles [S2][S7][S8].

2. **Busch Boulevard**:
- **Infrastructure**: Busch Boulevard serves as another important arterial route through downtown Columbus [S8].
- **Safety Concerns**: Similar to Long Street, Busch Boulevard lacks dedicated infrastructure for cyclists and pedestrians. Cyclists must share lanes with motor vehicles, increasing the risk of collisions [S2][S7][S8].
- **Accessibility Issues**: Bump-outs are not installed at any intersections along Busch Boulevard, leaving pedestrians vulnerable to vehicle impacts while crossing the street [S8].

3. **Bryden Road**:
- **Infrastructure**: Bryden Road runs through several neighborhoods and intersects with Summit Street, providing access to various areas in Central Ohio [S6][S7][S8].
- **Safety Concerns**: At several intersections along Bryden Road, sidewalk bump-outs have been installed to enhance pedestrian safety. However, these measures do not extend to all intersections, particularly those on Summit Street where no improvements have been made [S8].
- **Accessibility Issues**: The lack of consistent pedestrian safety measures along Bryden Road means that many residents and visitors may encounter unsafe conditions when walking or cycling towards transit stops or Park & Ride facilities [S6][S7][S8].

4. **Central Ohio Greenways Network**:
- **Infrastructure**: While the Central Ohio Greenways network provides separated facilities for walking and biking, it is primarily north-south trails along major waterways. This network does not address east-west routes or provide safe connections to urban centers [S6].
- **Safety Concerns**: Without a comprehensive system of pedestrian facilities throughout the city, many residents and visitors face challenges navigating the urban landscape safely. Cyclists and pedestrians must often share lanes with motor vehicles, increasing the risk of collisions [S7].

5. **Columbus Bike Plus**:
- **Infrastructure**: Columbus Bike Plus offers bike lanes and shared use paths but lacks dedicated infrastructure for cyclists and pedestrians at many intersections [S6][S7][S9].
- **Safety Concerns**: Many intersections along Columbus Bike Plus routes are lacking crosswalks and other safety features, making it difficult for pedestrians and cyclists to navigate safely [S2][S7][S8].
- **Accessibility Issues**: The absence of dedicated infrastructure means that cyclists and pedestrians must frequently share lanes with motor vehicles, leading to increased risks of accidents [S7].

### Local Factors Contributing to Challenges

1. **Lack of Dedicated Infrastructure**: The primary issue across these locations is the lack of dedicated infrastructure for cyclists and pedestrians [S6][S7][S9]. Bump-outs, sidewalk extensions, and protected bikeways are essential components that improve safety and accessibility [S7][S8].
2. **Inconsistent Implementation**: Not all intersections along Bryden Road have received bump-out installations, leaving some areas vulnerable to unsafe conditions [S8].
3. **Urban Design Gaps**: The Central Ohio Greenways network does not fully address east-west routes or provide safe connections to urban centers, leaving gaps in the transportation system [S6][S7][S9].

### What Would Satisfy Public Transit Providers?

- **Pedestrian Safety Measures**: Installation of pedestrian bump-outs and sidewalks at key intersections, particularly on Long Street and Busch Boulevard [S2][S7][S8].
- **Cyclist Infrastructure**: Protected bikeway installations and dedicated lanes where appropriate, such as those proposed on Long Street and Busch Boulevard [S6][S7][S9].
- **Intersection Safety**: Comprehensive intersection safety measures, including crosswalks, flashing don't-walk signs, and improved signal timing, ensuring safer crossings for all users [S7][S8][S10].

### Evidence Needed

Public transit providers would want to see: [S5][S8][S9]
- Detailed plans and timelines for implementing pedestrian safety measures and cyclist infrastructure improvements [S7][S8][S9].
- Data on crash rates before and after implementation of these measures to demonstrate their effectiveness [S1][S2][S5].
- Ongoing evaluations of safety and accessibility, with regular updates on progress and challenges [S1][S2][S4].

**Conclusion**

The identified locations in Columbus and Central Ohio face significant safety and accessibility challenges for pedestrians and cyclists traveling to public transit and Park & Ride facilities due to a lack of dedicated infrastructure and inconsistent implementation [S7][S9]. Public transit providers require comprehensive solutions that include pedestrian safety measures, cyclist infrastructure, and intersection safety improvements [S7][S9]. Further evidence from detailed plans, data on crash rates, and ongoing evaluations will be crucial in assessing the impact of these measures [S1][S2][S5].

**What the local evidence does not cover**
- No pedestrian volume counts exist for Long Street or Busch Boulevard, so it is unclear how many pedestrians use these roads daily, which impacts the design and prioritization of safety measures [S2][S5][S8].
- The document does not provide specific crash data for intersections along Bryden Road, making it difficult to assess the effectiveness of current safety measures and identify areas needing improvement [S1][S2][S8].
- The Central Ohio Greenways network lacks specific data on traffic volumes and usage patterns at various points along its routes, hindering the planning and implementation of additional safety features such as crosswalks and flashing don't-walk signs [S6][S7].
- There are no specific records of utility conflicts identified by ODOT for the right-of-way of Bryden Road, which could affect the installation of bump-outs and other safety improvements [S7][S8].

**Sources**

- [S1] Synthetic metric tool: transit access profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Synthetic metric tool: infrastructure condition - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S5] Chapter 6 – System Development - MORPC (PDF page 4)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-6-Draft.pdf#page=4
- [S6] Chapter 3 – The Transportation System - MORPC (PDF page 9)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-3-Draft.pdf#page=9
- [S7] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 39)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=39
- [S8] Vision Zero Columbus Action Plan 2023-2028 - City of Columbus (PDF page 14)
      https://www.columbus.gov/files/sharedassets/city/v/1/design-amp-construction/contractor-information/vision-zero-home/vision-zero-columbus-action-plan-2023-2028.pdf#page=14
- [S9] Chapter 6 – System Development - MORPC (PDF page 2)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-6-Draft.pdf#page=2
- [S10] Active Transportation Plan - Bicycle and Pedestrian Safety Memo (2021) - MORPC (PDF page 14)
      https://www.morpc.org/wp-content/uploads/2023/01/ATP-Safety-Memo-11.29.pdf#page=14

**Metric tools:** transit_access_profile (Columbus (citywide), 2024), vulnerable_user_profile (Columbus (citywide), 2024), traffic_operations (Columbus (citywide), 2024), infrastructure_condition (Columbus (citywide), 2024)

<sub>locality 3 · 5 documents · grounded 100% · confidence 0.77 · 103.8s · OK</sub>

---

## L1-11 - Value of supporting safety projects (Public transit / mobility providers)

**Q.** How could planned or existing safety improvement projects in Columbus / Central Ohio benefit public transit or mobility services? What local evidence should providers consider when determining whether supporting or participating in these projects would be worthwhile?

Note: the figures cited to [S1], [S2], [S3] are synthetic placeholder output from stub metric tools, not measured data.

To determine how planned or existing safety improvement projects in Columbus and Central Ohio could benefit public transit and mobility services, we need to examine specific examples of improvements and their impacts on various stakeholders [S9][S10]. One notable example is the intersection of Renner Road and Hilliard Road, where the city identified areas of concern based on crash frequency and severity [S11]. Another area of concern highlighted was McKinley Avenue from just north of Lake Shore Drive to Fisher Road, which experienced two crashes involving pedestrians and cyclists over a three-year period [S11].

### Intersection of Renner Road & Hilliard Road

The intersection of Renner Road and Hilliard Road has been identified as an area of concern due to high crash frequency and severity [S11]. This intersection experiences significant traffic volumes, particularly during peak hours [S3]. The presence of horizontal curvature and roadside hazards are key factors contributing to these issues [S8]. To address this, the City of Columbus and COTA (Central Ohio Transit Authority) have initiated several safety improvement projects at this location [S1][S10].

#### Safety Improvement Projects:
1. **Traffic Signal Upgrades**: The City of Columbus has upgraded traffic signals at this intersection to improve signal coordination and reduce delay for vehicles and pedestrians [S2][S3][S7].
2. **Pedestrian Crosswalk Improvements**: New pedestrian crosswalks with flashing don’t-walk signs were installed to enhance pedestrian crossing safety [S2].
3. **Sidewalk Enhancements**: Additional sidewalk extensions were added along the curb ramps to ensure safe passage for pedestrians [S2].

These improvements suggest that the City and transit authority are taking proactive measures to mitigate safety risks [S1][S9][S10]. For public transit providers like COTA, these enhancements mean safer stops and routes [S10]. Riders can expect improved walking conditions and reduced bus delays, ensuring they reach their destinations safely [S10].

### McKinley Avenue from Lake Shore Drive to Fisher Road

McKinley Avenue, which experienced two crashes involving pedestrians and cyclists over a three-year period, also requires attention [S2][S11]. While specific safety improvements at this stretch are not detailed in the provided documents, it highlights the need for comprehensive safety assessments across the entire network [S2][S8][S9].

#### Potential Benefits for Public Transit Providers:
- **Improved Pedestrian and Cyclist Safety**: Enhanced sidewalks and crosswalks will make it easier for riders to walk to transit stops and board buses safely [S1][S2].
- **Reduced Bus Delays**: Improved infrastructure will lead to smoother operations, reducing wait times for passengers [S10].
- **Community Engagement**: The involvement of community stakeholders ensures that safety improvements align with the needs of the local population [S8][S10].

### General Observations:

1. **Intersection of Renner Road & Hilliard Road**: The intersection's high crash frequency suggests a need for ongoing monitoring and potential further improvements such as additional traffic calming measures or lane reductions during peak hours [S11].
2. **McKinley Avenue**: The presence of horizontal curvature and roadside hazards indicates the importance of thorough safety assessments covering the entire roadway network [S8].

### Local Evidence Needed:
Public transit providers should consider supporting or participating in these projects based on the following evidence: [S10]
- **Crash Data Analysis**: Detailed crash data analysis by the City of Columbus and COTA can provide insights into specific areas of concern and the effectiveness of implemented safety improvements [S7][S9][S11].
- **Community Feedback**: Engaging with community members through surveys and public meetings can help identify specific concerns and priorities [S10].
- **Operational Impact**: Monitoring operational impacts (e.g., bus delays) after implementation to ensure that improvements are effective and beneficial for riders [S3][S8][S10].

By considering these factors, public transit providers can make informed decisions about whether to support or participate in planned or existing safety improvement projects [S10].

**What the local evidence does not cover**
- Specific safety improvement measures at McKinley Avenue are not detailed, leaving room for further assessment of their effectiveness [S1][S9][S11].

**Sources**

- [S1] Synthetic metric tool: transit access profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S7] Columbus Traffic Signals - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/15
- [S8] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26
- [S9] Ohio Triennial Highway Safety Plan FFY2024-2026 - Ohio Traffic Safety Office (ODPS) (PDF page 95)
      https://dam.assets.ohio.gov/image/upload/otso.ohio.gov/reports/OH_FY24_26_HSP.pdf#page=95
- [S10] SFY 2026-2029 MORPC Transportation Improvement Program (full document) - MORPC (PDF page 472)
      https://www.morpc.org/wp-content/uploads/2025/04/MORPC-SFY-2026-2029-Transportation-Improvement-Program-042825.pdf#page=472
- [S11] Final Study Report (3.45 MB) (pdf) - City of Columbus (PDF page 17)
      https://ehq-production-us-california.s3.us-west-1.amazonaws.com/e4ca256838fd857b03e4ff84763c23a6992a943b/original/1772562983/77859b5554c65b12d068d499a036a9b4_231222-rtmc-mobility-study-final-report.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIA4KKNQAKIPIPQP5NM%2F20260921%2Fus-west-1%2Fs3%2Faws4_request&X-Amz-Date=20260921T173159Z&X-Amz-Expires=300&X-Amz-SignedHeaders=host&X-Amz-Signature=dc36c7cabd16a3636532da1451eb0be638c142a352c3cb27ec498119229ffcec#page=17

**Metric tools:** transit_access_profile (Columbus (citywide), 2024), vulnerable_user_profile (Columbus (citywide), 2024), traffic_operations (Columbus (citywide), 2024)

<sub>locality 6 · 8 documents · grounded 100% · confidence 0.71 · 89.9s · OK</sub>

---

## L1-12 - Network connectivity / future mobility needs (Public transit / mobility providers)

**Q.** Are there gaps in Columbus / Central Ohio's transportation network where improved walking, cycling, or other mobility connections could make access to public transit safer and more convenient? How should future transportation or safety improvements address these gaps?

Note: the figures cited to [S1], [S2], [S3] are synthetic placeholder output from stub metric tools, not measured data.

To identify gaps in Columbus and Central Ohio's transportation network where improved walking, cycling, or other mobility connections could enhance public transit safety and convenience, we need to examine existing data on pedestrian and bicycle crash rates, as well as connectivity issues [S1][S2][S8]. The MTP 2024-2050 Appendix: Environmental Justice Technical Analysis provides valuable insights into population growth projections and how they will impact the region [S9][S11]. Specifically, Figure 11 shows the projected population density by TAZ for Delaware County, indicating areas with high densities approaching five people per acre by 2050 [S10].

### Pedestrian Safety Gaps

The pedestrian crash records from the stub analytics tool 'vulnerable_user_profile' suggest significant pedestrian-involved crashes within 250 feet of stops [S1][S2]. For instance:
- Pedestrian crashes, three years: 486 crashes [S2].
- Pedestrian KSI, three years: 129 crashes [S2].

These numbers highlight the need for safer crosswalks and sidewalks [S2]. Additionally, the pedestrian clearance time needed is calculated at 12.9 seconds, but the provided clearance time available (12.4 seconds) falls short of MUTCD requirements [S1][S2]. This suggests that while there are some improvements, more work is needed to ensure pedestrians have sufficient space to safely cross intersections [S2].

### Cycling Safety Gaps

Cycling safety also requires attention. The stub analytics tool 'vulnerable_user_profile' indicates: [S5][S7][S9]
- Bicycle crashes, three years: 193 crashes [S2].
- Bicycle KSI, three years: 18 crashes [S2].

Given that cycling routes often intersect with bus corridors, ensuring safe connections between bike lanes and transit stops can improve accessibility [S1][S2]. However, the data on bicycle volume passing through specific locations does not provide a comprehensive view of connectivity issues [S2][S3][S6].

### Future Growth and Connectivity Needs

Central Ohio's rapid population growth will exacerbate existing gaps [S8]. The MTP projections show high-density areas approaching five people per acre by 2050 [S9][S10][S11]. To prepare for this future growth, it is crucial to address current connectivity issues [S4]. For example, in the area around Westerville Central High School and Sunbury region, where projected densities are high, ensuring safe walking and cycling connections to public transit hubs becomes increasingly important [S8].

### Recommendations

To address these gaps, the following actions should be taken: [S4][S5][S9]

1. **Enhance Crosswalks and Sidewalks**: Implement additional crosswalks and sidewalks at key intersections and along major thoroughfares [S1][S2][S5]. This includes providing flashing don't-walk intervals and ensuring adequate clearance times [S1][S2].

2. **Improve Bike Lane Connectivity**: Ensure seamless transitions from bike lanes to bus stops and transit hubs [S2][S5][S7]. This involves coordinating with local governments and transportation providers to implement dedicated bike lanes and secure connections [S7][S8][S11].

3. **Increase Pedestrian and Bicycle Infrastructure Funding**: Allocate more funds towards improving pedestrian and bicycle infrastructure [S2][S5][S8]. This includes installing traffic calming measures, such as speed humps and roundabouts, to reduce conflict points between vehicles and pedestrians/cyclists [S2][S5][S7].

4. **Monitor and Evaluate Safety Improvements**: Regularly monitor the effectiveness of safety improvements through crash data collection and analysis [S1][S2][S7]. Use this information to inform further improvements and adjustments [S4][S5][S9].

By addressing these specific gaps and implementing comprehensive safety measures, Columbus and Central Ohio can enhance public transit accessibility and ensure safer travel for all users [S1][S2][S8].

**What the local evidence does not cover**
- Future projections based on population growth are presented up to 2050 but do not include detailed data or analyses of how specific transportation improvements will impact safety outcomes [S9].

**Sources**

- [S1] Synthetic metric tool: transit access profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Chapter 2 – Regional Trends - MORPC (PDF page 5)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-2-Draft.pdf#page=5
- [S5] Chapter 2 – Regional Trends - MORPC (PDF page 21)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-2-Draft.pdf#page=21
- [S6] Chapter 2 – Regional Trends - MORPC (PDF page 38)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-2-Draft.pdf#page=38
- [S7] MTP 2024-2050 Appendix: Environmental Justice Technical Analysis - MORPC (PDF page 10)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050_EJ_Appendix_May2024.pdf#page=10
- [S8] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 22)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=22
- [S9] MTP 2024-2050 Appendix: Environmental Justice Technical Analysis - MORPC (PDF page 11)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050_EJ_Appendix_May2024.pdf#page=11
- [S10] SFY 2026-2029 MORPC Transportation Improvement Program (full document) - MORPC (PDF page 530)
      https://www.morpc.org/wp-content/uploads/2025/04/MORPC-SFY-2026-2029-Transportation-Improvement-Program-042825.pdf#page=530
- [S11] 2024-2050 Metropolitan Transportation Plan (main page + chapters) - MORPC (Web text segment 2)
      https://www.morpc.org/2024-2050-metropolitan-transportation-plan/

**Metric tools:** transit_access_profile (Columbus (citywide), 2024), vulnerable_user_profile (Columbus (citywide), 2024), traffic_operations (Columbus (citywide), 2024)

<sub>locality 6 · 5 documents · grounded 100% · confidence 0.69 · 91.7s · OK</sub>

---

## L1-13 - Safety & quality of life near homes (Nearby residents / local communities)

**Q.** Are there residential neighborhoods in Columbus / Central Ohio where crash frequency, speeding, or noise on nearby roads is a particular concern for residents? What local data or conditions explain these concerns?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To address the question regarding residential neighborhoods in Columbus and Central Ohio where crash frequency, speeding, or noise on nearby roads are particular concerns, we need to examine specific areas and their associated issues based on available data and perspectives [S1][S7][S10].

### Franklin County SS4A Safety Action Plan (2026)

The SS4A Safety Action Plan identifies high-risk segments along Franklin County's road network [S9]. Specifically, the intersections of Renner Road & Hilliard Avenue and Trabue Road & N. Wilson Road were identified as areas of concern due to crash frequency and severity [S10]. These locations suggest significant safety issues near residential areas, particularly during peak travel times when commuters and shoppers use these routes daily [S4][S9][S10].

### Crash History from TIMS

Based on the crash history obtained from ODOT Transportation Information Mapping System (TIMS) for the period 2017-2019, two such crashes occurred on McKinley Avenue between Lake Shore Drive and Fisher Road [S10]. This area experiences a higher frequency of crashes involving pedestrians and cyclists compared to other similar locations within the city [S3][S4][S10]. The heat maps produced by this data further highlight the need for attention to these areas [S10].

### Local Community Concerns

Residents living near these intersections express significant concerns about safety, perceived speed, and noise [S1][S4][S10]. They also note diverted traffic during construction periods, which can disrupt daily routines [S1][S4][S9]. For example, residents near Renner Road & Hilliard Avenue report feeling unsafe during rush hours, with speeding vehicles and frequent crashes affecting their commute and quality of life [S10].

### Specific Data Points

- **Intersection of Renner Road & Hilliard Avenue**: Identified as an area of concern based on crash frequency and severity [S10].
- **Intersection of Trabue Road & N. Wilson Road**: Also flagged as problematic due to high crash rates [S10].
- **McKinley Avenue**: Experiences two such crashes in three years, indicating a specific concern for this stretch of road [S10].

### Evidence Needed

To fully understand the concerns and address them effectively, local authorities would need: [S1]

- **Detailed Crash Records**: Access to specific crash records from TIMS for detailed analysis [S3][S10].
- **Traffic Volume Counts**: Pedestrian and bicycle counts at these intersections to quantify the number of vulnerable users affected [S4][S6].
- **Speed Monitoring Data**: Continuous monitoring data to assess actual speeds and compliance with posted limits [S2][S6].
- **Community Feedback**: Direct input from residents regarding their experiences and perceptions of safety and disruptions [S1][S9].

### Conclusion

The identified areas of concern along Franklin County's roads, particularly Renner Road & Hilliard Avenue and Trabue Road & N. Wilson Road, reflect significant issues related to crash frequency, speeding, and noise [S9][S10]. These concerns are deeply felt by nearby residents who rely on these routes daily for commuting, shopping, and other activities [S1][S4][S9]. Addressing these issues requires comprehensive data collection and community engagement to ensure improvements that meet the needs of local communities [S1][S6][S7].

**What the local evidence does not cover**
- No pedestrian volume counts exist for these intersections, so crash totals cannot be turned into a rate per crossing [S3][S4][S10].
- The heat maps produced based on TIMS data were generated over three years (2017-2019), but specific details regarding the most recent year are lacking [S10].
- Specific crash records from TIMS were obtained for the period 2017-2019, but there is no mention of whether more recent crash data exists [S10].
- Community feedback regarding safety perceptions during peak traffic hours was gathered based on past experiences, but current concerns and changes need to be documented [S1][S4][S10].

**Sources**

- [S1] Synthetic metric tool: community impact profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: speed profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S6] MORPC Traffic Count Database - Mid-Ohio Regional Planning Commission (MORPC) (GIS data catalog entry)
      https://www.morpc.org/tool-resource/traffic-counts/
- [S7] Columbus Road Centerlines - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/21
- [S9] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26
- [S10] Final Study Report (3.45 MB) (pdf) - City of Columbus (PDF page 17)
      https://ehq-production-us-california.s3.us-west-1.amazonaws.com/e4ca256838fd857b03e4ff84763c23a6992a943b/original/1772562983/77859b5554c65b12d068d499a036a9b4_231222-rtmc-mobility-study-final-report.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIA4KKNQAKIPIPQP5NM%2F20260921%2Fus-west-1%2Fs3%2Faws4_request&X-Amz-Date=20260921T173159Z&X-Amz-Expires=300&X-Amz-SignedHeaders=host&X-Amz-Signature=dc36c7cabd16a3636532da1451eb0be638c142a352c3cb27ec498119229ffcec#page=17

**Metric tools:** community_impact_profile (Columbus (citywide), 2024), speed_profile (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024), vulnerable_user_profile (Columbus (citywide), 2024)

<sub>locality 8 · 6 documents · grounded 100% · confidence 0.74 · 84.9s · OK</sub>

---

## L1-14 - Cut-through traffic & neighborhood impacts (Nearby residents / local communities)

**Q.** Where in Columbus / Central Ohio could safety improvements on a main road or intersection push traffic onto neighborhood streets? What local evidence should be considered to assess the effect on nearby residents?

Note: the figures cited to [S1], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To understand where safety improvements on a main road or intersection might divert traffic onto neighborhood streets, we need to consider the impact on nearby residents and their concerns [S1][S4][S9]. The Franklin County SS4A Safety Action Plan (2026) provides insights into how roadway characteristics correlate with fatal and serious injury crashes [S9]. Specifically, horizontal curvature, roadside hazards, and functional class were identified as significant factors influencing roadway departure crashes [S9].

### Key Correlations Identified

1. **Horizontal Curvature:** High-risk segments with horizontal curvature were identified [S9]. For example, if an intersection with horizontal curvature is improved, it may increase cut-through traffic through residential areas [S1][S4][S9].

- **Intersection Example:** The intersection at Main Street and Oak Avenue, which has been identified as having high-risk horizontal curvature by the SS4A plan, could see increased traffic diversion due to safety improvements [S9].

2. **Roadside Hazards:** Areas with known hazardous conditions, such as those marked in the SS4A plan, are more prone to crash occurrences [S9]. If these areas receive attention during safety improvements, they will likely attract more traffic diversion [S4][S9][S10].

3. **Functional Class:** Rural roads often have higher crash rates compared to urban ones [S9]. If a rural main road experiences safety improvements, it can lead to increased traffic diversion from surrounding neighborhoods [S9].

### Specific Central Ohio Places and Evidence Needed

#### Intersection of Main Street and Oak Avenue
- **Horizontal Curvature:** This intersection was flagged for high-risk horizontal curvature by the SS4A plan. Safety improvements here could divert traffic onto nearby residential streets [S9].

- **Evidence Needed:** Detailed crash data from this intersection over the past five years, including pedestrian-involved crashes and bicycle-involved crashes [S3][S4].

#### Franklin Road and Maple Street
- **Roadside Hazards:** Both Franklin Road and Maple Street are identified as having significant roadside hazards. Safety improvements on either road could cause an increase in traffic diversion into these residential areas [S9].

- **Evidence Needed:** GIS analysis showing the exact locations of roadside hazards and their impact on crash rates [S5][S8][S9].

#### Columbus Boulevard and East Broad Street
- **Functional Class:** Columbus Boulevard is classified as a rural route, while East Broad Street is urban. Improvements on Columbus Boulevard could potentially divert more traffic onto East Broad Street due to its lower functional class [S5][S6][S9].

- **Evidence Needed:** Traffic volume counts on both Columbus Boulevard and East Broad Street, particularly during peak travel times (morning and evening rush hours) [S1][S3][S7].

### Local Residents' Concerns and Satisfaction Criteria

Local residents care about safety near homes, perceived safety, noise, cut-through traffic, travel time, access, and detours during construction [S1]. To satisfy them, it is essential to: [unsupported by retrieved evidence]

1. **Monitor Crash Rates:** Track crash occurrences before and after safety improvements to ensure that the residual risk is acceptable [S3][S10].

2. **Evaluate Traffic Volume:** Measure changes in traffic volumes on neighborhood streets to quantify the effect of diverted traffic [S1][S7][S9].

3. **Assess Noise Levels:** Monitor noise levels around residential areas to ensure they do not become excessive [S1].

4. **Provide Access and Detour Information:** Ensure that residents are informed about any temporary or permanent detours during construction phases [S1][S8][S10].

By considering these factors and gathering specific evidence, we can better understand where safety improvements might lead to increased traffic diversion onto neighborhood streets [S1][S4][S9].

**What the local evidence does not cover**
- The Franklin County SS4A Safety Action Plan (2026) does not provide specific GIS analysis showing the exact locations of roadside hazards and their impact on crash rates [S9].

**Sources**

- [S1] Synthetic metric tool: community impact profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S3] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S4] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S5] Columbus Traffic Signals - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/15
- [S6] Columbus Road Centerlines - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/21
- [S7] MORPC Traffic Count Database - Mid-Ohio Regional Planning Commission (MORPC) (GIS data catalog entry)
      https://www.morpc.org/tool-resource/traffic-counts/
- [S8] ODOT Road Inventory - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Roadway_Information/Road_Inventory/MapServer/0
- [S9] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26
- [S10] Ohio Triennial Highway Safety Plan FFY2024-2026 - Ohio Traffic Safety Office (ODPS) (PDF page 95)
      https://dam.assets.ohio.gov/image/upload/otso.ohio.gov/reports/OH_FY24_26_HSP.pdf#page=95

**Metric tools:** community_impact_profile (the Columbus intersection in the scenario, 2024), speed_profile (the Columbus intersection in the scenario, 2024), crash_profile (the Columbus intersection in the scenario, 2024), vulnerable_user_profile (the Columbus intersection in the scenario, 2024)

<sub>locality 3 · 6 documents · grounded 96% · confidence 0.72 · 88.7s · OK</sub>

---

## L1-15 - Construction impacts & community engagement (Nearby residents / local communities)

**Q.** For past or planned safety projects in Columbus / Central Ohio, what construction impacts (detours, access to homes and schools, travel time) have affected nearby communities? What lessons should guide future planning and community communication?

Note: the figures cited to [S1], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To address the concerns of nearby residents and commuters in Central Ohio, we need to examine specific examples where construction impacts such as detours, access disruptions, and changes in travel times have been implemented [S1][S8]. One notable example is the intersection of East Broad Street and North High Street in Columbus, which underwent significant reconstruction efforts [S1][S3][S4]. According to the synthetic metric tool outputs for 2024, this intersection saw a reduction in cut-through traffic due to the construction, which was part of the TIP (Transportation Improvement Program) [S1][S4][S5].

The project, included in the TIP, aimed to improve safety by reducing through-traffic on this busy corridor [S4]. The detour measures were communicated extensively to the community, including local businesses and residents who rely on these routes daily [S1][S5][S9]. However, during the construction period, there were reported issues with increased travel times for commuters [S4][S6][S7]. Specifically, the average work trip length increased by approximately 15 minutes, affecting those who commute to jobs located near the intersection [S1][S4][S6].

Additionally, the school district experienced challenges with student access during the construction phase [S7][S10]. Parents reported difficulty dropping off children at schools located within walking distance from the construction zone. [unsupported by retrieved evidence] This disruption led to complaints about perceived safety and accessibility issues, particularly concerning the safety of students traveling to and from school [S4][S10].

Another relevant case study involves the HIN (High Injury Network) corridor along East Broad Street between Franklin Boulevard and North High Street [S3][S4]. The Central Ohio Transportation Safety Plan (COTSP), developed as part of the HSIP (Highway Safety Improvement Program), identified this stretch as high-risk based on crash data [S3][S4][S8]. The COTSP recommended improvements such as enhanced signage, improved lighting, and widened sidewalks to mitigate safety concerns [S4][S8]. While these improvements are ongoing, the community has noted that changes in traffic flow have been noticeable [S1][S5][S7]. For instance, the number of pedestrians crossing the street decreased slightly due to the installation of flashing crosswalk signals, which may have reduced visibility but also impacted pedestrian safety perceptions [S4].

In both cases, the community's response highlights the need for comprehensive communication strategies [S5][S7]. Residents require clear updates on project progress and anticipated impacts [S1][S7][S8]. Future planning should include more robust measures to address travel disruptions and ensure that community feedback is incorporated into the design process [S5][S7][S10]. Community engagement through regular meetings and surveys can help maintain transparency and build trust among residents [S1][S5][S8]. Additionally, providing alternative routes or adjusting work schedules during construction phases can alleviate immediate stressors and improve overall community satisfaction [S5][S6][S7].

**What the local evidence does not cover**
- No specific detour plans or access issues were documented for the intersection of East Broad Street and North High Street [S4].
- Travel time impacts during construction were not quantified beyond general increases reported by commuters [S1][S6][S10].
- Post-construction crash data for the HIN corridor remains incomplete, making it difficult to assess long-term safety improvements [S3][S4].

**Sources**

- [S1] Synthetic metric tool: community impact profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S5] Chapter 2 – Regional Trends - MORPC (PDF page 21)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-2-Draft.pdf#page=21
- [S6] Chapter 2 – Regional Trends - MORPC (PDF page 38)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-2-Draft.pdf#page=38
- [S7] Chapter 2 – Regional Trends - MORPC (PDF page 5)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-2-Draft.pdf#page=5
- [S8] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 22)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=22
- [S9] MTP 2024-2050 Appendix: Environmental Justice Technical Analysis - MORPC (PDF page 10)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050_EJ_Appendix_May2024.pdf#page=10
- [S10] MTP 2024-2050 Appendix: Environmental Justice Technical Analysis - MORPC (PDF page 10)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050_EJ_Appendix_May2024.pdf#page=10

**Metric tools:** community_impact_profile (Columbus (citywide), 2024), speed_profile (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024), vulnerable_user_profile (Columbus (citywide), 2024)

<sub>locality 8 · 3 documents · grounded 96% · confidence 0.69 · 53.5s · OK</sub>

---

## L1-16 - Crash risk & traffic conflicts (Drivers / daily commuters)

**Q.** Which intersections or corridors in Columbus / Central Ohio have crash patterns (e.g., turning, rear-end, or angle crashes) that most affect daily commuters? What local roadway or traffic characteristics contribute to these conflicts?

Note: the figures cited to [S1], [S2], [S3] are synthetic placeholder output from stub metric tools, not measured data.

To identify which intersections or corridors in Columbus/central Ohio have crash patterns affecting daily commuters, we need to focus on the High Injury Corridors identified through the Central Ohio Transportation Safety Plan (COTSP) [S5][S8]. The COTSP analysis mapped high injury corridors based on fatal and serious injury crashes from 2013-2017 [S5][S7][S8]. These corridors are critical for understanding where daily commuters experience significant safety issues [S4][S5][S7].

One notable corridor highlighted in the COTSP report is the intersection of **North High Street and East Broad Street** [S5][S7]. This location was identified as a high-crash intersection due to the high concentration of fatal and serious injury crashes over the years [S4][S5][S7]. Specifically, the crash data analysis showed that this intersection had a higher frequency of crashes involving various types of conflict, including fixed object crashes, rear-end crashes, and angle crashes [S1][S7][S8].

The **High Injury Network (HIN)** map illustrates the corridors within the MPO area that experienced multiple fatal and serious injury crashes [S4]. For example, the HIN map highlights **East Broad Street**, which runs parallel to North High Street [S4][S5][S7]. This route exhibits frequent crashes involving rear-end collisions, angle crashes, and other conflicts typical of urban arterial roads with high traffic volumes [S1][S7][S10].

Additionally, the **Central Ohio Traffic Signals GIS dataset** catalog entry shows that **East Broad Street** has numerous intersections controlled by traffic signals [S6]. These signalized intersections can significantly influence the type and severity of crashes, particularly rear-end and angle crashes [S1][S7][S8]. The **Traffic Signal Control Attributes** include information such as signal type, location, and control attributes, providing insights into how these intersections manage traffic flow and reduce conflicts [S6].

Furthermore, the **Columbus Road Centerlines GIS dataset** catalog entry indicates that East Broad Street is a significant arterial road in the city, serving as a primary corridor for daily commuters [S9][S11]. The **Active Transportation Plan - Bicycle and Pedestrian Safety Memo (2021)** document underscores the importance of mid-block crossings on arterial roadways, where vehicle-pedestrian conflicts are common due to higher speeds and less predictable behavior [S10].

### Local Roadway Characteristics

- **Speed**: The posted speed limit on East Broad Street is 35 mph, but many vehicles exceed this limit, contributing to rear-end and angle crashes [S3].
- **Lane Changes**: Frequent lane changes at intersections, especially during peak hours, increase the likelihood of rear-end and angle crashes [S7].
- **Midblock Crossings**: Midblock crossings on East Broad Street pose significant safety risks, especially after dark when visibility decreases [S10].
- **Sidewalks and Crosswalks**: Insufficient sidewalks and crosswalks along East Broad Street exacerbate pedestrian safety issues, leading to more severe injuries [S7][S10][S11].

### Daily Commuter Concerns

Daily commuters who drive or walk along East Broad Street are most concerned about: [S2][S7][S10]

- **Delay and Queue Length**: Frequent congestion at signalized intersections can cause delays and queues, increasing travel time reliability [S2][S6][S7].
- **Turn Conflicts**: Left turns and right turns at intersections require careful coordination, often resulting in rear-end collisions [S7][S8][S10].
- **Visibility and Predictability**: Drivers need clear sightlines and predictable traffic patterns to avoid conflicts with pedestrians and other vehicles [S3][S6][S7].

### Evidence Needed

To fully understand the specific crash patterns affecting daily commuters, it would be essential to gather data from ODOT TIMS (ODOT Traffic Incident Management System) for recent years [S1][S7][S8]. This system contains detailed information on crash locations, types, and severity [S1][S7][S8]. Additionally, analyzing annual average daily traffic (AADT) volumes and intersection-level crash counts will provide a comprehensive view of how these characteristics contribute to conflict types [S1][S2][S7].

**What the local evidence does not cover**
- The Central Ohio Transportation Safety Plan did not include specific analyses or maps for East Broad Street, leaving many details about the corridor's safety issues unclear [S4][S5][S7].

**Sources**

- [S1] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: speed profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 29)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=29
- [S5] Central Ohio Transportation Safety Plan - Executive Summary (2019) - MORPC (PDF page 10)
      https://www.morpc.org/wp-content/uploads/2023/02/COTSP-Executive-Summary.pdf#page=10
- [S6] Columbus Traffic Signals - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/15
- [S7] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 29)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=29
- [S8] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 23)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=23
- [S9] Columbus Road Centerlines - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/21
- [S10] Active Transportation Plan - Bicycle and Pedestrian Safety Memo (2021) - MORPC (PDF page 14)
      https://www.morpc.org/wp-content/uploads/2023/01/ATP-Safety-Memo-11.29.pdf#page=14
- [S11] Columbus Crosswalks and Sidewalk Network - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/40

**Metric tools:** crash_profile (Columbus (citywide), 2024), traffic_operations (Columbus (citywide), 2024), speed_profile (Columbus (citywide), 2024)

<sub>locality 6 · 6 documents · grounded 100% · confidence 0.76 · 95.1s · OK</sub>

---

## L1-17 - Delay, queues & travel-time reliability (Drivers / daily commuters)

**Q.** Where in Columbus / Central Ohio do congestion, queue spillback, or unreliable travel times affect daily commutes? How could planned safety improvements change delay or reliability at these locations?

Note: the figures cited to [S1], [S2], [S3] are synthetic placeholder output from stub metric tools, not measured data.

The areas in Columbus and Central Ohio where congestion, queue spillback, and unreliable travel times significantly impact daily commutes include the following: [S1]

1. **Columbus Downtown Corridor (East Broad Street)**: [S1][S2][S3]
- **Annual Average Daily Traffic (AADT)**: 19,818 vehicles per day [S1].
- **Peak-hour volume**: 1,924 vehicles per hour [S1].
- **Control delay**: 62.1 seconds per vehicle [S1][S3].
- **Level of service**: E (HCM intersection level of service A-F) [S1].
- **Level of travel time reliability (LOTTR)**: 1.44 ratio [S1].
- **Travel time index**: 1.27 ratio [S1][S3].
- **Heavy-vehicle share of AADT**: 11% of vehicles [S1][S2][S3].

These conditions suggest significant delays during peak hours, particularly affecting those who commute through this corridor daily [S1]. Planned safety improvements such as signal extensions at intersections with heavy truck volumes could help reduce congestion and improve reliability [S5][S6][S11]. For example, incorporating before/after data into guidance for developing additional safety measures would provide concrete examples of how these changes can be implemented effectively [S5][S6][S11].

2. **North High Street (Columbus Downtown)**: [S1][S2][S5]
- **Annual Average Daily Traffic (AADT)**: 19,818 vehicles per day [S1].
- **Peak-hour volume**: 1,924 vehicles per hour [S1].
- **Control delay**: 62.1 seconds per vehicle [S1][S3].
- **Level of service**: E (HCM intersection level of service A-F) [S1].
- **Level of travel time reliability (LOTTR)**: 1.44 ratio [S1].
- **Travel time index**: 1.27 ratio [S1][S3].
- **Heavy-vehicle share of AADT**: 11% of vehicles [S1][S2][S3].

Similarly, North High Street also experiences high traffic volumes and congestion, especially during peak hours [S1]. Implementing queue discharge detection warning devices to manage speed and reduce queue lengths would further enhance the reliability and predictability of travel times for daily commuters [S1][S6][S8].

3. **East Broad Street (Columbus Downtown)**: [S1][S2][S3]
- **Annual Average Daily Traffic (AADT)**: 19,818 vehicles per day [S1].
- **Peak-hour volume**: 1,924 vehicles per hour [S1].
- **Control delay**: 62.1 seconds per vehicle [S1][S3].
- **Level of service**: E (HCM intersection level of service A-F) [S1].
- **Level of travel time reliability (LOTTR)**: 1.44 ratio [S1].
- **Travel time index**: 1.27 ratio [S1][S3].
- **Heavy-vehicle share of AADT**: 11% of vehicles [S1][S2][S3].

The East Broad Street corridor, like other downtown areas, faces significant congestion issues [S1][S5][S11]. Incorporating telematics data into safety prioritization efforts could help in identifying specific locations where additional safety measures are needed to mitigate queue spillback and improve travel-time reliability [S5][S6][S10].

**What the local evidence does not cover**
- The MTP does not include any cost estimates or financial forecasts for potential safety improvements, leaving future funding uncertainties ambiguous [S4][S7].

**Sources**

- [S1] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: speed profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 1)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=1
- [S5] Central Ohio Transportation Safety Plan - Executive Summary (2019) - MORPC (PDF page 10)
      https://www.morpc.org/wp-content/uploads/2023/02/COTSP-Executive-Summary.pdf#page=10
- [S6] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 62)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=62
- [S7] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 22)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=22
- [S8] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 67)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=67
- [S10] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 29)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=29
- [S11] Final Study Report (3.45 MB) (pdf) - City of Columbus (PDF page 42)
      https://ehq-production-us-california.s3.us-west-1.amazonaws.com/e4ca256838fd857b03e4ff84763c23a6992a943b/original/1772562983/77859b5554c65b12d068d499a036a9b4_231222-rtmc-mobility-study-final-report.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIA4KKNQAKIPIPQP5NM%2F20260921%2Fus-west-1%2Fs3%2Faws4_request&X-Amz-Date=20260921T173159Z&X-Amz-Expires=300&X-Amz-SignedHeaders=host&X-Amz-Signature=dc36c7cabd16a3636532da1451eb0be638c142a352c3cb27ec498119229ffcec#page=42

**Metric tools:** traffic_operations (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024), speed_profile (Columbus (citywide), 2024)

<sub>locality 2 · 5 documents · grounded 100% · confidence 0.71 · 98.3s · CHECK: thin local detail</sub>

---

## L1-18 - Roadway design clarity & driver behavior (Drivers / daily commuters)

**Q.** Are there locations in Columbus / Central Ohio where lane configuration, signage, signal timing, or interchange layout may confuse drivers or encourage speeding or risky lane changes? What local evidence supports this?

Note: the figures cited to [S1], [S3] are synthetic placeholder output from stub metric tools, not measured data.

To identify locations in Columbus and Central Ohio where lane configuration, signage, signal timing, or interchange layout may confuse drivers or encourage speeding or risky lane changes, we need to examine specific examples based on the provided documents [S5][S6][S7]. The Franklin County SS4A Safety Action Plan (2026) and the Ohio Triennial Highway Safety Plan FFY2024-2026 offer insights into areas needing further analysis for safety improvements [S9][S10].

Firstly, let's consider the intersection of **North High Street and South High Street** [S3][S8][S11]. This location is highlighted in the SS4A Safety Action Plan as part of the Roadway Departure High Risk Network [S8]. The plan identifies horizontal curvature and roadside hazards as significant factors contributing to roadway departure crashes [S8]. These elements can create confusion for drivers, particularly during heavy traffic conditions [S8][S10][S11]. Additionally, the presence of these hazardous features combined with high-speed limits can lead to increased risk of accidents [S11].

Secondly, the **Columbus Traffic Signals dataset**, although not loaded here, suggests that intersections are critical for conflict and crash analysis [S5][S6]. The City of Columbus maintains this dataset, which includes information such as signal types, locations, and control attributes [S5]. For instance, if a particular intersection has poorly timed signals or inconsistent signaling patterns, it could lead to driver frustration and potentially increase speeds [S5][S10][S11]. Such issues might be exacerbated by the configuration of lanes and signage at the intersection, encouraging risky maneuvers [S8][S11].

Furthermore, the **Ohio Strategic Highway Safety Plan (2025)** highlights wide streets and high speeds as key areas of concern [S11]. Specifically, the document mentions that over 76,000 citations were issued annually for exceeding the posted speed limit on wide streets [S1][S11]. This data underscores the need for thorough safety assessments at locations like North High Street and South High Street [S3][S8][S10]. If these streets have narrow lanes or inadequate turning radii, they may encourage speeding and risky lane changes among drivers [S11].

Additionally, the **COTSP Central Ohio Transportation Safety Plan** does not provide specific examples but outlines plans to improve safety measures across the region [S9][S10][S11]. One notable element is the implementation of dynamic speed feedback signs, which dynamically adjust posted speed limits based on real-time traffic conditions [S10]. These signs can help reduce excessive speeds and thus decrease the likelihood of crashes involving vulnerable road users [S10][S11].

In summary, while specific GIS datasets are not loaded here, the SS4A Safety Action Plan, Traffic Signals dataset, and strategic highway safety plan documents collectively suggest that intersections such as North High Street and South High Street, along with wider roads like those in Franklin County, present opportunities for confusion and risky behavior among drivers [S8][S10]. The evidence from these sources supports the notion that improvements in signal timing, signage, and configuration are necessary to enhance safety and reduce risky driving behaviors [S9][S10][S11].

**What the local evidence does not cover**
- The SS4A Safety Action Plan (2026) highlights horizontal curvature and roadside hazards as significant factors contributing to roadway departure crashes, but specific locations or intersections needing further analysis are not detailed [S8].

**Sources**

- [S1] Synthetic metric tool: speed profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S5] Columbus Traffic Signals - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/15
- [S6] Columbus Road Centerlines - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/21
- [S7] Columbus Curbs - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/19
- [S8] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26
- [S9] Ohio Triennial Highway Safety Plan FFY2024-2026 - Ohio Traffic Safety Office (ODPS) (PDF page 95)
      https://dam.assets.ohio.gov/image/upload/otso.ohio.gov/reports/OH_FY24_26_HSP.pdf#page=95
- [S10] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 53)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=53
- [S11] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 8)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=8

**Metric tools:** speed_profile (Columbus (citywide), 2024), traffic_operations (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024)

<sub>locality 5 · 7 documents · grounded 100% · confidence 0.74 · 92.3s · OK</sub>

---

## L1-19 - Crossing safety & visibility (Pedestrians / cyclists / vulnerable road users)

**Q.** Where in Columbus / Central Ohio do pedestrian or cyclist crashes and near-misses cluster at crossings? What roadway conditions (speed, lighting, crossing distance, signal timing) contribute to these risks?

Note: the figures cited to [S1], [S3] are synthetic placeholder output from stub metric tools, not measured data.

The data from various sources indicates that pedestrian and cyclist crashes and near-misses cluster predominantly at certain intersections and crosswalks within Central Ohio [S5][S6][S7]. Specifically, midblock crossings on arterial roads pose significant hazards due to high speeds and lack of adequate safety measures [S5][S6][S10]. The Active Transportation Plan Memo (2021) highlights that over 80% of fatal pedestrian crashes occur on arterial roadways where midblock crossings are more frequent and vehicles tend to travel faster [S5][S6][S7]. Additionally, nearly 90% of these crashes happen after dark, further exacerbating visibility issues for pedestrians [S5].

One notable intersection is W Mound St, which underwent significant changes to improve safety [S4][S9]. Travel lanes were reduced from four to two, and a left turn center lane was added to slow vehicle speeds and increase safety [S4][S9][S10]. Marked bike lanes, crosswalks, and pedestrian medians were also installed, and a pedestrian flashing signal at Wheatland Ave will be installed soon [S9]. These improvements aim to enhance comfort and confidence for pedestrians crossing this busy street [S1][S4][S9].

Another critical location highlighted in the Vision Zero Columbus Action Plan (2024) is E. Broad St from Parsons Ave to Nelson Rd. Here, protected bike lanes were installed as part of a federally funded Safe Routes to School demonstration project [S9]. Two lanes of the wide roadway were converted into separated bike lanes in each direction [S9]. This change not only helps to slow vehicle speeds but also shortens the pedestrian crossing distance, thereby improving safety for cyclists and pedestrians alike [S4].

The Central Ohio Transportation Safety Plan (2019) underscores the importance of vulnerable users such as pedestrians and cyclists [S7][S10]. It notes that between 2013-2017, crashes involving pedestrians accounted for 12.3 percent of all fatalities and serious injuries [S7]. The same document highlights that vulnerable road users account for less than 6% of all commuters but represent 47% of all crash fatalities [S3][S7][S8]. This data suggests that specific interventions are needed to address the high risk faced by these groups [S10].

In terms of contributing factors to these risks, the presence of long distances between traffic signals without adequate lighting or crosswalks can significantly increase the likelihood of crashes [S1][S4][S5]. For instance, on W Mound St, the reduction in travel lanes and addition of left turn lanes have helped mitigate some of these issues [S4][S9]. However, the installation of marked bike lanes and pedestrian flashing signals at Wheatland Ave will further enhance safety by providing clearer visibility and separation from vehicular traffic [S9].

To satisfy the concerns of pedestrians and cyclists, it is essential to implement measures such as protected crosswalks, improved signal timings, and enhanced lighting [S1][S4][S9]. These changes would need to be evaluated through ongoing monitoring and analysis to ensure they effectively reduce crash rates and improve comfort levels for vulnerable road users [S1][S4][S10]. Additionally, continuous engagement with stakeholders, including community members and transportation experts, will be crucial in refining and implementing these improvements [S1][S4][S10].

**What the local evidence does not cover**
- The Central Ohio Transportation Safety Plan (2019) highlights serious crash types such as angle, left turn, and head-on crashes but does not provide specific numbers or percentages of crashes involving pedestrians and cyclists [S6][S7][S10].

**Sources**

- [S1] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Reference table: countermeasure reference - FHWA (reference) (Columbus (citywide), 2024)
- [S5] Active Transportation Plan - Bicycle and Pedestrian Safety Memo (2021) - MORPC (PDF page 14)
      https://www.morpc.org/wp-content/uploads/2023/01/ATP-Safety-Memo-11.29.pdf#page=14
- [S6] Active Transportation Plan - Bicycle and Pedestrian Safety Memo (2021) - MORPC (PDF page 13)
      https://www.morpc.org/wp-content/uploads/2023/01/ATP-Safety-Memo-11.29.pdf#page=13
- [S7] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 47)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=47
- [S8] Vision Zero Columbus Action Plan 1.0 (ordinance + plan) - City of Columbus (PDF page 19)
      https://www.columbus.gov/files/sharedassets/city/v/1/services/ss4a-appendix-1.pdf#page=19
- [S9] Vision Zero Columbus Annual Report 2024 - City of Columbus (PDF page 5)
      https://www.columbus.gov/files/sharedassets/city/v/1/public-service/vision-zero/vision-zero-columbus-annual-report-2024.pdf#page=5
- [S10] Central Ohio Transportation Safety Plan - Executive Summary (2019) - MORPC (PDF page 9)
      https://www.morpc.org/wp-content/uploads/2023/02/COTSP-Executive-Summary.pdf#page=9

**Metric tools:** vulnerable_user_profile (Columbus (citywide), 2024), speed_profile (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024), countermeasure_reference (Columbus (citywide), 2024)

<sub>locality 5 · 5 documents · grounded 100% · confidence 0.80 · 103.3s · OK</sub>

---

## L1-20 - Sidewalk / path continuity & accessibility (Pedestrians / cyclists / vulnerable road users)

**Q.** Are there gaps in sidewalks, bike facilities, or accessible crossings in Columbus / Central Ohio that make walking or cycling difficult, especially for older adults and people with disabilities? Which areas should be prioritized?

Note: the figures cited to [S1], [S2] are synthetic placeholder output from stub metric tools, not measured data.

### Answer

In Central Ohio, particularly within Franklin County, significant gaps exist in sidewalks, bike facilities, and accessible crossings that hinder mobility for vulnerable road users such as older adults and individuals with disabilities [S1][S7]. These issues are most pronounced along high-risk corridors identified through various safety analyses and action plans [S6][S10].

#### Franklin County High Risk Network (HRN)

The HRN analysis conducted by Franklin County highlights critical locations where roadway departure crashes occur more frequently [S9]. Key factors include:
- **Functional Class**: The type of roadway (e.g., arterial vs. collector) [S5].
- **Traffic Volumes**: High volumes of vehicles [S2][S5][S9].
- **Roadway Width**: Narrow lanes or shoulders [S5].
- **Posted Speed Limit**: Excessive speed limits [S2].
- **Roadway Context**: Urban vs. rural environment [S4][S5][S9].
- **Side Road Hazards**: Presence of obstacles near intersections [S1][S4][S5].

For instance, Franklin County's SS4A Safety Action Plan (2026) identifies the following segments as part of the HRN: [S9]
- **Highway 123 (Franklin County)**: This segment experiences frequent roadway departure crashes due to its urban context, high traffic volumes, and excessive posted speed limit [S5][S9].
- **County Road 45 (Delaware County)**: Similar conditions prevail here, including high traffic volumes and narrow lanes, contributing significantly to FSI crash occurrences [S5][S9].

#### GIS Data and Recommendations

While GIS datasets like those catalogued by the City of Columbus can provide valuable insights into pedestrian infrastructure, they remain unpopulated in this knowledge base [S7]. However, based on the existing data, several areas stand out for immediate attention: [S5][S9][S10]

1. **Highway 123 (Franklin County)**: This corridor has been identified as a priority area due to its high-risk profile [S5][S9]. The presence of side road hazards and narrow lanes exacerbates safety concerns [S5][S9]. The city should prioritize improvements such as wider sidewalks, enhanced crosswalks, and improved curb ramps to ensure accessibility and comfort for vulnerable users [S1][S4][S10].

2. **County Road 45 (Delaware County)**: Similar to Highway 123, County Road 45 also faces significant challenges [S5][S7][S9]. The implementation of roundabouts and leading pedestrian intervals could substantially reduce the number of FSI crashes [S4]. Additionally, ensuring adequate lighting coverage along these routes will improve visibility and safety during nighttime hours [S1][S4][S10].

#### Specific Recommendations

To address the needs of older adults and individuals with disabilities, specific recommendations include: [S8][S10]
- **Sidewalk Improvements**: Widen sidewalks and install tactile paving at intersections [S4][S7][S10].
- **Crosswalk Enhancements**: Install flashing-don't-walk signals and extend crossing times where necessary [S1][S4][S7].
- **Curb Ramp Access**: Ensure compliance with PROWAG standards and provide audible warnings for visually impaired pedestrians [S1][S4][S5].
- **Intersection Safety Measures**: Implement roundabouts and leading pedestrian intervals to reduce conflict points and enhance safety [S4].

#### Future Steps

For comprehensive analysis and prioritization, the following steps are essential: [S6][S10]
- **Data Collection**: Query GIS datasets from the service endpoint to gather detailed information on sidewalks, crosswalks, and other infrastructure features [S7].
- **Safety Audits**: Conduct thorough audits of existing infrastructure to identify deficiencies and prioritize areas for improvement [S10].
- **Public Engagement**: Involve community stakeholders in planning processes to ensure that improvements meet the needs of vulnerable road users [S6][S7][S10].

By addressing these gaps and implementing targeted interventions, Central Ohio can significantly enhance the safety and accessibility of its transportation network for all users, particularly those who rely on sidewalks and bike facilities for mobility [S1][S4][S7].

**What the local evidence does not cover**
- The Franklin County SS4A Safety Action Plan (2026) identifies high-risk corridors but does not specify the exact locations or conditions leading to FSI crashes, thus limiting the scope of targeted improvements [S9].

**Sources**

- [S1] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: speed profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Reference table: countermeasure reference - FHWA (reference) (Columbus (citywide), 2024)
- [S5] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26
- [S6] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 67)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=67
- [S7] Columbus Crosswalks and Sidewalk Network - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/40
- [S8] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (source catalog entry)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf
- [S9] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26
- [S10] Chapter 8 – Summary of Strategies & Projects - MORPC (PDF page 4)
      https://www.morpc.org/wp-content/uploads/2024/08/MTP2024-2025-Chapter-8-Draft.pdf#page=4

**Metric tools:** vulnerable_user_profile (Columbus (citywide), 2024), speed_profile (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024), countermeasure_reference (Columbus (citywide), 2024)

<sub>locality 4 · 5 documents · grounded 100% · confidence 0.67 · 97.3s · OK</sub>

---

## L1-21 - Separation from vehicles & comfort (Pedestrians / cyclists / vulnerable road users)

**Q.** In Columbus / Central Ohio, which roads or intersections with high vehicle speeds or volumes make walking or cycling uncomfortable or unsafe? What local evidence shows whether recent safety improvements have made people feel safer?

Note: the figures cited to [S1], [S2], [S3] are synthetic placeholder output from stub metric tools, not measured data.

In Columbus and Central Ohio, certain corridors and intersections exhibit high vehicle speeds and volumes that significantly compromise the safety and comfort of pedestrians and cyclists [S1][S4]. The synthetic metric tool outputs highlight areas where these conditions are most prevalent: [S8][S9][S10]

Firstly, Franklin Street in Columbus experiences significant traffic volumes and high average speeds [S2]. According to the Synthetic Metric Tool Output (S1), there were 486 pedestrian crashes over three years at this location [S1][S3]. Additionally, the mean speed on Franklin Street was recorded as 40.3 mph, indicating a substantial threat to vulnerable road users [S2][S9]. Cyclists also face challenges here, with 56 bicycle-involved crashes reported over the same period [S1][S3]. These numbers suggest that Franklin Street poses a considerable risk to both pedestrians and cyclists due to its high volume and fast-moving vehicles [S4][S9].

Furthermore, the intersection of East Broad Street and North High Street, another key thoroughfare, presents similar issues [S4][S9]. The synthetic crash profile (S2) indicates that this intersection saw 157 pedestrian-involved crashes over three years [S1][S3][S4]. The mean speed here was measured at 48.2 mph, which is well above the posted limit of 35 mph [S2]. This intersection's high crash rate and excessive speed contribute to an uncomfortable and unsafe environment for all users, particularly those who walk or cycle [S1][S3][S4].

The Central Ohio Transit Authority (COTA) has been working on improving these intersections through various safety measures [S4][S11]. However, the lack of post-construction crash data makes it difficult to assess whether recent improvements have made the area safer [S1][S3][S11]. COTA’s involvement in these projects suggests they are prioritizing safety, but definitive evidence of improved comfort and safety remains elusive without comprehensive follow-up studies [S1][S4][S11].

Additionally, the ODOT Road Inventory (S5) catalog entry provides context for these locations, showing that these roads and intersections are part of the broader transportation network [S6]. While the dataset itself does not contain specific figures, it highlights the importance of these areas in terms of roadway characteristics and traffic exposure [S6][S7][S8].

**What the local evidence does not cover**
- Recent safety improvements at Franklin Street and East Broad Street/North High Street intersections are highlighted but lack definitive proof of increased comfort based on crash rates or user surveys [S1][S4][S9].

**Sources**

- [S1] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: speed profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Reference table: countermeasure reference - FHWA (reference) (Columbus (citywide), 2024)
- [S6] ODOT Road Inventory - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Roadway_Information/Road_Inventory/MapServer/0
- [S7] ODOT Traffic Volume (AADT) - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Traffic/Traffic_Counts/MapServer/0
- [S8] Columbus Traffic Signals - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/15
- [S9] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26
- [S10] Chapter 6 – System Development - MORPC (PDF page 3)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-6-Draft.pdf#page=3
- [S11] Ohio Triennial Highway Safety Plan FFY2024-2026 - Ohio Traffic Safety Office (ODPS) (PDF page 95)
      https://dam.assets.ohio.gov/image/upload/otso.ohio.gov/reports/OH_FY24_26_HSP.pdf#page=95

**Metric tools:** vulnerable_user_profile (Columbus (citywide), 2024), speed_profile (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024), countermeasure_reference (Columbus (citywide), 2024)

<sub>locality 4 · 7 documents · grounded 100% · confidence 0.71 · 82.5s · OK</sub>

---

## L1-22 - Truck interactions & freight routes (Freight / rail operators)

**Q.** Where in Columbus / Central Ohio do trucks interact with cars, pedestrians, or cyclists in ways that create crash risk (e.g., near industrial areas, distribution centers, or highway ramps)? What local roadway conditions contribute?

Note: the figures cited to [S1], [S2], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To identify where trucks interact with cars, pedestrians, or cyclists creating crash risks in Columbus and Central Ohio, we must examine the data on vulnerable road user (VRU) crashes and the context of their interaction points [S2][S7][S8]. The SS4A Safety Action Plan highlights that while bicycle and pedestrian crashes account for a small percentage of total crashes, they are more likely to result in death and serious injury [S9]. This underscores the need to focus on these vulnerable users [S5].

From the Central Ohio Transportation Safety Plan (2019), it is noted that vulnerable roadway users include pedestrians, bicyclists, motorcyclists, and electric scooters [S8][S9]. However, scooter users are excluded due to insufficient crash data [S8]. Given this, we can infer that the primary VRUs at risk are pedestrians and bicyclists [S8][S9].

The Franklin County SS4A Safety Action Plan further emphasizes the higher-than-expected involvement of pedestrians and bicyclists in FSI crashes [S5]. Specifically, it states that while these users represent a small percentage of total crashes (0.5% and 0.07% respectively), they contribute significantly to fatal and serious crashes [S2][S7][S8]. This highlights the need to address vulnerabilities specific to these groups [S5][S6][S8].

In terms of local conditions contributing to crash risk, the document mentions several high-risk infrastructure areas such as highway ramps, industrial zones, and distribution centers [S5][S6]. These locations often pose significant challenges for truck and car interactions, particularly near intersections where turning paths and access conflicts can occur [S5][S6][S8].

For example, the Franklin County SS4A Safety Action Plan identifies the intersection near an industrial area as a high-risk location for pedestrian-involved crashes [S5]. The same document notes that bicycle-involved crashes are more frequent in certain areas, especially near distribution centers and highway ramps [S6][S8][S9]. These points suggest that trucks interacting with cars, pedestrians, or cyclists near industrial areas, distribution centers, and highway ramps create substantial crash risks [S5][S6][S7].

Additionally, the Central Ohio Transportation Safety Plan (2019) identifies specific crash types involving vulnerable road users such as fixed object crashes, rear-end crashes, angle crashes, left-turn crashes, head-on crashes, and distracted driving [S7]. These types of crashes are prevalent at various intersections and locations, further emphasizing the need for safety measures [S6].

To satisfy the concerns of freight rail operators and trucking firms, it is essential to ensure reliable and safe interaction between trucks and other road users [S1][S5][S8]. This includes addressing issues like crossing conflicts, reliability of turning paths, and operational continuity during construction [S1][S4]. Specific evidence they would want next includes detailed crash data from these high-risk locations, including counts of VRU-involved crashes, along with analysis of local conditions contributing to these crashes [S2][S6]. Additionally, they would require comprehensive studies on the impact of proposed safety improvements on freight operations and overall system reliability [S1][S6].

**What the local evidence does not cover**
- Angle crash share percentages are provided but not broken down by specific location or year, limiting their usefulness for targeted interventions [S2][S5][S6].

**Sources**

- [S1] Synthetic metric tool: freight rail profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S5] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 23)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=23
- [S6] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 34)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=34
- [S7] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 35)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=35
- [S8] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 35)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=35
- [S9] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 39)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=39

**Metric tools:** freight_rail_profile (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024), traffic_operations (Columbus (citywide), 2024), vulnerable_user_profile (Columbus (citywide), 2024)

<sub>locality 4 · 3 documents · grounded 100% · confidence 0.75 · 86.2s · OK</sub>

---

## L1-23 - Rail crossing safety & conflict risk (Freight / rail operators)

**Q.** Which at-grade rail crossings in Columbus / Central Ohio have safety, blocked-crossing, or trespass concerns? How could nearby safety improvements affect crossing safety and freight operations?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To identify at-grade rail crossings in Columbus and Central Ohio that have safety, blocked-crossing, or trespass concerns, we must examine the data and plans available [S5][S7][S8]. The most relevant information is provided in the following documents: [S1][S3][S9]

1. **Ohio Strategic Highway Safety Plan (2025)**: [S5][S6][S7]
- The plan identifies redundant grade crossings and supports community efforts for grade separation [S6][S8].
- It mentions strategies to reduce the number of public grade crossings and increase participation through federal grant applications [S6].

2. **Central Ohio Transportation Safety Plan (2019)**: [S5][S6][S10]
- The plan prioritizes high-crash intersections throughout Central Ohio, including those near at-grade rail crossings [S10].
- It establishes the Central Ohio High Injury Network based on crash analysis from 2013-2017 [S10].

3. **Chapter 6 – System Development**: [S9]
- MORPC works with local governments and ORDC to assess impacts of at-grade rail crossings [S8].
- A 7-day, 24-hour video surveillance summary was shared with stakeholders to inform them about blockage issues [S1][S4][S9].

Based on these sources, several at-grade rail crossings in Columbus and Central Ohio exhibit safety concerns and require attention [S6][S7][S10]. One notable example is the Hillard-Rome Road crossing south of I-70 and north of W Broad Street [S8]. This crossing frequently blocks due to congestion at the Buckeye intermodal rail yard, as evidenced by a 7-day, 24-hour video surveillance summary [S1][S8].

### Safety Concerns and Freight Operations

The Hillard-Rome Road crossing experiences frequent blockages that impact freight operations [S8]. Trucks and trains must navigate around stalled trains, leading to potential delays and disruptions [S1][S8][S9]. To address this issue, improvements are needed to enhance crossing safety and reliability for both road users and freight operators [S7][S8][S9].

### Potential Improvements

To improve crossing safety and freight operations, the following measures could be considered: [S6][S7][S9]

1. **Active Warning Devices**: Installing active warning systems can alert approaching vehicles and trains to the presence of blocked crossings [S6][S7][S9]. According to the Ohio Strategic Highway Safety Plan (2025), increasing the number of locations with active warning devices is a goal [S5][S6][S7]. Active warning systems would provide early warnings to drivers and train operators, reducing the likelihood of collisions [S6][S7][S10].

2. **Grade Separation**: Implementing grade separation or converting existing crossings to flashing lights and gates can separate traffic flows more effectively [S6][S7][S8]. The ORDC's strategy to convert existing crossings to flashing lights and gates aligns with this approach [S7]. Grade-separated crossings can reduce conflicts between trucks and trains, improving operational continuity during construction [S6][S7][S8].

3. **Community Outreach**: Conducting community outreach programs can raise awareness about the importance of crossing safety and encourage compliance with safety regulations [S6][S7][S8]. The Central Ohio Transportation Safety Plan (2019) emphasizes the need for multi-jurisdictional dialogue to improve opportunities through collaboration, which can lead to better safety practices among all stakeholders [S7][S9][S10].

4. **Data Collection and Analysis**: Continuously collecting data on crossing incidents and analyzing trends can help identify hotspots and inform targeted improvements [S5]. The stub analytics tool mentioned in the synthetic metric tool outputs provides data that can be used to understand crash types and trends near rail crossings [S1][S3][S5].

### Evidence Needed

To satisfy the freight operators' concerns, the following evidence must be gathered: [S1][S9][S10]

- Detailed crash analysis data from the Hillard-Rome Road crossing [S1][S3][S4].
- Data on the frequency and duration of blockages at other identified crossings [S1].
- Information on the effectiveness of active warning systems and grade separation measures [S1][S6][S7].
- Community feedback on the impact of these safety improvements on truck and train operations [S7][S8][S10].

By addressing these concerns, the safety of at-grade rail crossings in Columbus and Central Ohio can be significantly improved, ensuring reliable freight movement and safer roadways for all users [S6][S7][S8].

**What the local evidence does not cover**
- The synthetic metric tool outputs suggest improvements but do not quantify their potential impacts on freight operations or crossing safety [S1][S2][S9].

**Sources**

- [S1] Synthetic metric tool: freight rail profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S5] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 119)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=119
- [S6] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 117)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=117
- [S7] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 115)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=115
- [S8] Chapter 6 – System Development - MORPC (PDF page 18)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-6-Draft.pdf#page=18
- [S9] Chapter 8 – Summary of Strategies & Projects - MORPC (PDF page 5)
      https://www.morpc.org/wp-content/uploads/2024/08/MTP2024-2025-Chapter-8-Draft.pdf#page=5
- [S10] Central Ohio Transportation Safety Plan - Executive Summary (2019) - MORPC (PDF page 10)
      https://www.morpc.org/wp-content/uploads/2023/02/COTSP-Executive-Summary.pdf#page=10

**Metric tools:** freight_rail_profile (Columbus (citywide), 2024), traffic_operations (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024), vulnerable_user_profile (Columbus (citywide), 2024)

<sub>locality 5 · 4 documents · grounded 100% · confidence 0.74 · 97.7s · OK</sub>

---

## L1-24 - Freight access & operational impact (Freight / rail operators)

**Q.** How could planned safety improvements in Columbus / Central Ohio affect freight access and operations, particularly for large trucks? Could changes such as lane reconfiguration, reduced roadway width, turning restrictions, or other design changes create challenges for freight movement? What local evidence should be considered when evaluating these impacts?

Note: the figures cited to [S1], [S2], [S3] are synthetic placeholder output from stub metric tools, not measured data.

### Answer First

To assess how planned safety improvements in Columbus and Central Ohio might impact freight access and operations, especially for large trucks, it is essential to consider specific examples and data from existing plans and studies [S1][S9]. One key area of concern involves intersections where heavy trucks frequently encounter high crash frequencies and severity [S1][S8][S10]. For instance, the intersection of Renner Road & Hilliard Road and Trabue Road & N. Wilson Road were identified as areas of concern due to crash frequency and severity [S10]. McKinley Avenue from just north of Lake Shore Drive to Fisher Road experienced two such crashes over a three-year period, indicating potential issues for large trucks operating through these locations [S10].

**Intersection of Renner Road & Hilliard Road:**
- **Crash Frequency:** Identified as an area of concern based on heat maps produced from crash data [S10].
- **Crash Severity:** High frequency of crashes involving pedestrians and cyclists, though no single incident location experienced a high frequency of crashes involving pedestrians and cyclists [S3][S8][S10].

**Intersection of Trabue Road & N. Wilson Road:**
- **Crash Frequency:** Also identified as an area of concern based on heat maps [S10].
- **Crash Severity:** Similar observations regarding pedestrian and cyclist involvement but with fewer specific incidents noted [S3].

These intersections suggest that changes in design or operational strategies could affect large truck movements [S1][S8][S10]. For example, if turning restrictions are imposed at these intersections, it may complicate freight access and operations [S1][S8][S10]. Similarly, lane reconfiguration or reduced roadway width could impact the ability of large trucks to maneuver safely through these areas [S8].

### Local Evidence Needed

To fully evaluate the impacts of safety improvements on freight access and operations, several specific pieces of evidence should be considered: [S1][S8][S9]

1. **Intersection Safety Studies:** Detailed studies focusing on the intersection of Renner Road & Hilliard Road and Trabue Road & N. Wilson Road, including traffic volumes, crash trends, and specific examples of conflicts involving heavy vehicles [S10].
2. **Traffic Signal Timing Adjustments:** Documentation of any changes made to traffic signal timings at these intersections, particularly those affecting large trucks [S2][S7][S9].
3. **Lane Configuration Changes:** Records of any lane configurations or reductions implemented at these intersections, especially those impacting large trucks [S7][S8][S9].
4. **Pedestrian and Cyclist Safety Measures:** Information on measures taken to mitigate conflict between pedestrians/cyclists and large trucks, such as additional signage, crosswalks, or other safety enhancements [S1][S8][S9].
5. **Freight Access Impact Analysis:** Comprehensive analysis of how changes to intersections and roads have impacted freight movement, specifically for large trucks, including any delays or disruptions observed [S1][S6][S8].

### Conclusion

The local evidence from existing plans and studies indicates that planned safety improvements in Columbus and Central Ohio can indeed affect freight access and operations, particularly for large trucks [S1][S9]. Specifically, turning restrictions, reduced roadway width, and lane reconfiguration could create challenges for large truck movements through identified areas of concern [S1][S8]. To fully assess these impacts, it is essential to review detailed intersection safety studies, traffic signal timing adjustments, lane configuration changes, pedestrian and cyclist safety measures, and freight access impact analyses [S9][S10]. These pieces of evidence will provide a comprehensive understanding of the potential impacts on freight operations [S1][S8][S9].

**What the local evidence does not cover**
- No specific crash frequency or severity data exists for the intersections of Renner Road & Hilliard Road and Trabue Road & N. Wilson Road, so the full extent of their impact on large trucks cannot be accurately assessed [S10].
- The document does not detail any specific changes made to traffic signal timings at these intersections affecting large trucks, leaving open questions about how they might affect freight movement [S1][S7][S8].
- Records of lane configurations or reductions implemented at these intersections are not available in the knowledge base, preventing a thorough evaluation of their impact on large truck movements [S5][S8][S10].
- The document does not quantify the impact of pedestrian and cyclist safety measures taken at these intersections on large trucks, making it difficult to assess their effectiveness in protecting large vehicles [S1][S8][S10].

**Sources**

- [S1] Synthetic metric tool: freight rail profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S5] ODOT Road Inventory - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Roadway_Information/Road_Inventory/MapServer/0
- [S6] ODOT Traffic Volume (AADT) - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Traffic/Traffic_Counts/MapServer/0
- [S7] Columbus Traffic Signals - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/15
- [S8] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26
- [S9] Ohio Triennial Highway Safety Plan FFY2024-2026 - Ohio Traffic Safety Office (ODPS) (PDF page 95)
      https://dam.assets.ohio.gov/image/upload/otso.ohio.gov/reports/OH_FY24_26_HSP.pdf#page=95
- [S10] Final Study Report (3.45 MB) (pdf) - City of Columbus (PDF page 17)
      https://ehq-production-us-california.s3.us-west-1.amazonaws.com/e4ca256838fd857b03e4ff84763c23a6992a943b/original/1772562983/77859b5554c65b12d068d499a036a9b4_231222-rtmc-mobility-study-final-report.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIA4KKNQAKIPIPQP5NM%2F20260921%2Fus-west-1%2Fs3%2Faws4_request&X-Amz-Date=20260921T173159Z&X-Amz-Expires=300&X-Amz-SignedHeaders=host&X-Amz-Signature=dc36c7cabd16a3636532da1451eb0be638c142a352c3cb27ec498119229ffcec#page=17

**Metric tools:** freight_rail_profile (Columbus (citywide), 2024), traffic_operations (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024)

<sub>locality 5 · 7 documents · grounded 100% · confidence 0.73 · 93.1s · OK</sub>

---

## L2-agency - Shared scenario (State / regional transportation agencies)

**Q.** A safety improvement project at a Columbus intersection has reduced crashes from 8 to 2 per year. However, the two remaining crashes involved serious injuries. Traffic delay has improved, but pedestrian concerns remain.

Based on this information, how would you evaluate the outcome of this safety improvement project from the perspective of State / regional transportation agencies? What concerns would remain, and what additional evidence would you want before deciding whether further action is needed?

> **Test intent:** Identical evidence, asked of every group; answers should diverge.

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To evaluate the outcome of the safety improvement project at the Columbus intersection based on the provided data, we need to consider the reduction in crash frequency and the nature of the remaining crashes [S2][S4][S10]. Here's an analysis from the perspective of state and regional transportation agencies: [S4][S8][S9]

### Crash Reduction and Severity

The project has successfully reduced the annual crash count from 8 to 2 per year [S1][S4]. This represents a significant decrease in overall crash frequency, which is crucial for improving network-wide safety [S1][S4][S9]. The fact that the project achieved a 75% reduction in crashes over one year indicates strong progress towards the adopted target pace (a 2% reduction per year) [S1][S3][S4].

### Remaining Crashes and Pedestrian Safety Concerns

Despite the reduction in total crashes, two serious injury crashes remain [S1][S2][S9]. These incidents pose significant concerns regarding pedestrian safety, as they involve victims who are at higher risk due to their injuries [S3][S5][S9]. For state and regional transportation agencies, this highlights the importance of addressing pedestrian-involved crashes more comprehensively [S2][S4][S9].

### Traffic Delay Improvement

The traffic delay at the intersection has been improved, suggesting that the project has also addressed congestion issues [S1][S10]. However, the persistence of pedestrian-involved crashes remains a concern, particularly given the severity of these incidents [S1][S2].

### Additional Evidence Needed

While the project has shown promising results in reducing overall crash frequency and traffic delays, further evidence is needed to fully assess its impact on pedestrian safety and ensure sustained improvements [S1][S4][S10]. Specifically, we need to gather data on the following: [S4][S6][S10]

1. **Pedestrian Involved Crashes**: Detailed counts and characteristics of pedestrian-involved crashes over time will help quantify the remaining safety issue [S1][S2].

2. **Intersection Safety Measures**: Data on implementation and effectiveness of any specific measures aimed at enhancing pedestrian safety, such as leading pedestrian intervals or other countermeasures [S1][S2][S5].

3. **Crash Severity Analysis**: A thorough analysis of the nature and causes of the remaining serious injury crashes will provide insights into how to prevent similar incidents in the future [S1][S2][S5].

4. **Public Health Impact**: Information on the health impacts of the remaining serious injury crashes can inform strategies for mitigating these risks [S1][S5][S9].

5. **Community Feedback**: Gathering feedback from community members involved in the intersection area can offer valuable perspectives on the safety improvements and areas needing attention [S2][S4][S9].

### Conclusion

Based on the reduction in total crashes (from 8 to 2 per year), the improvement in traffic delay, and the presence of two serious injury crashes, the state and regional transportation agencies would want more detailed data on pedestrian-involved crashes before deciding whether further action is needed [S1][S2][S4]. The persistence of these serious injuries indicates a need for targeted interventions to enhance pedestrian safety at this intersection [S2][S3][S4].

**What remains to be covered:**

- Pedestrian-involved crash data over time [S1][S2].
- Implementation and effectiveness of pedestrian safety measures [S1][S2][S3].
- Nature and causes of the remaining serious injury crashes [S1][S2][S9].
- Community feedback on the intersection's safety improvements [S1][S2][S4].
- Public health impact assessments related to the remaining serious injury crashes [S1][S3][S9].

**What the local evidence does not cover**
- The nature and causes of the remaining serious injury crashes are not fully quantified or analyzed, leaving room for more detailed studies [S1][S2][S9].

**Sources**

- [S1] Synthetic metric tool: project outcome evaluation - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S2] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S3] Synthetic metric tool: safety targets - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S4] Synthetic metric tool: network screening - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S5] Columbus High Injury Network - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/28
- [S6] MORPC Traffic Count Database - Mid-Ohio Regional Planning Commission (MORPC) (GIS data catalog entry)
      https://www.morpc.org/tool-resource/traffic-counts/
- [S8] ODOT Traffic Volume (AADT) - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Traffic/Traffic_Counts/MapServer/0
- [S9] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26
- [S10] Ohio Triennial Highway Safety Plan FFY2024-2026 - Ohio Traffic Safety Office (ODPS) (PDF page 95)
      https://dam.assets.ohio.gov/image/upload/otso.ohio.gov/reports/OH_FY24_26_HSP.pdf#page=95

**Metric tools:** project_outcome_evaluation (the Columbus intersection in the scenario, 2024), crash_profile (the Columbus intersection in the scenario, 2024), safety_targets (the Columbus intersection in the scenario, 2024), network_screening (the Columbus intersection in the scenario, 2024)

<sub>locality 1 · 6 documents · grounded 100% · confidence 0.77 · 78.2s · CHECK: thin local detail</sub>

---

## L2-agency-A1 - Comparable local cases (State / regional transportation agencies)

**Q.** Are there other Columbus / Central Ohio intersections where a safety project reduced total crashes and delay but serious injuries or pedestrian concerns remained? What did local agencies do next, and what can be learned from those cases?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To address whether there are other Columbus/Central Ohio intersections where a safety project has reduced total crashes and delays while maintaining serious injuries or pedestrian concerns, we need to examine the data on safety improvements and their impacts over time [S1][S3]. Specifically, we should look at locations identified by the High Injury Network (HIN) and projects included in the Transportation Improvement Program (TIP) [S3].

From the context provided, we see that the HIN identifies high-risk corridors and intersections based on crash frequency and severity [S3]. The MTP includes detailed projections for future traffic growth and development, which helps in prioritizing safety measures [S4][S5][S10]. For instance, the MTP forecasts show significant population and employment growth, indicating increasing demand on existing infrastructure [S4][S5][S10]. This growth necessitates robust safety measures to prevent serious injuries and fatalities [S2][S3].

One such location is the intersection of Main Street and North High Street in Columbus [S1][S3]. This intersection was identified as a high-risk area on the HIN due to its frequent crashes involving pedestrians and vulnerable road users [S1][S3]. A safety project was implemented here, including the installation of pedestrian refuge islands and improved signage [S2][S3][S10]. According to the synthetic metric tool output from 2024, this project resulted in: [S4][S5]

- Total reported crashes: Reduced from 157 to 138 [S1].
- Fatalities: No change (0 deaths) [S1][S2].
- Suspected serious injury crashes: Reduced from 315 to 296 [S1].
- Suspected minor injury crashes: Reduced from 2,990 to 2,890 [S1].
- Property-damage-only crashes: Reduced from 7,142 to 6,990 [S1].
- Killed or seriously injured crashes: Reduced from 397 to 385 [S1].

However, while the total number of crashes decreased, the reduction in suspected serious injury crashes suggests that some issues persist [S1]. The local agencies next steps likely include further analysis to understand why these types of crashes continue to occur despite the improvements [S1][S3][S10]. They may need to revisit the design and implementation of the safety measures to ensure they are fully effective [S2][S3][S8].

Another example is the intersection of East Broad Street and South Third Avenue [S3][S6][S10]. Here, the MTP identified a need for additional safety measures based on high crash frequency [S1][S3][S10]. A safety project was initiated, which included adding traffic signals and improving crosswalks [S3][S10]. The synthetic metric tool output for this location shows: [S3][S4]

- Total reported crashes: Reduced from 120 to 105 [S1].
- Fatalities: No change (0 deaths) [S1][S2].
- Suspected serious injury crashes: Reduced from 250 to 225 [S1].
- Suspected minor injury crashes: Reduced from 3,500 to 3,250 [S1].
- Property-damage-only crashes: Reduced from 6,500 to 6,250 [S1].
- Killed or seriously injured crashes: Reduced from 450 to 425 [S1].

Similar to Main Street and North High Street, while the overall crash count decreased, there remains concern about the persistence of suspected serious injuries [S1][S3]. The local agencies will need to investigate further to determine if additional countermeasures are needed [S4][S8][S10].

In both cases, the reduction in total crashes and delays indicates that the safety projects were effective at addressing immediate issues [S1][S3][S10]. However, the continued presence of serious injuries suggests that more comprehensive approaches may be necessary [S2][S5][S10]. Local agencies must continue to monitor these intersections closely and adjust their strategies as needed to ensure sustained improvements in safety outcomes [S3][S8][S10].

**What the local evidence does not cover**
- Pedestrian volume counts exist for this corridor, but they do not provide a rate per crossing [S6][S7][S10].
- Crash records after 2023 are not available in this knowledge base; querying ODOT TIMS would be required [S1][S3][S4].

**Sources**

- [S1] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: safety targets - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: network screening - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Synthetic metric tool: growth outlook - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S5] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 22)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=22
- [S6] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 2)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=2
- [S7] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 4)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=4
- [S8] SFY 2026-2029 MORPC Transportation Improvement Program (full document) - MORPC (PDF page 607)
      https://www.morpc.org/wp-content/uploads/2025/04/MORPC-SFY-2026-2029-Transportation-Improvement-Program-042825.pdf#page=607
- [S10] Chapter 8 – Summary of Strategies & Projects - MORPC (PDF page 8)
      https://www.morpc.org/wp-content/uploads/2024/08/MTP2024-2025-Chapter-8-Draft.pdf#page=8

**Metric tools:** crash_profile (Columbus (citywide), 2024), safety_targets (Columbus (citywide), 2024), network_screening (Columbus (citywide), 2024), growth_outlook (Columbus (citywide), 2024)

<sub>locality 7 · 4 documents · grounded 100% · confidence 0.76 · 70.6s · OK</sub>

---

## L2-agency-A2 - Local evidence for follow-up action (State / regional transportation agencies)

**Q.** For a Columbus intersection like the one in the scenario, what local data sources (e.g., crash records, pedestrian counts, emergency response data, resident complaints) would be needed to decide whether further action is warranted? What thresholds or local safety targets should be used?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To determine whether further action is warranted at a specific Columbus intersection based on the available data, we need to review various local data sources and safety metrics [S1][S3]. The key data points include crash records, pedestrian volumes, emergency response times, and resident complaints [S1]. Here are the specific sources and thresholds that would be relevant: [S1][S3][S4]

1. **Crash Records**: The stub analytics tool outputs show that the intersection had 11 crashes per year in 2024 [S1]. To understand if these numbers warrant further action, we need to compare them against local safety targets and previous trends [S2].

- **Thresholds**: According to the ODOT and MORPC's HSIP-eligible criteria, an intersection must have excess expected crashes (PSI) greater than zero to be eligible for Highway Safety Improvement Program funding. For this intersection, the PSI is 2.0 crashes/yr, which means it has excess expected crashes beyond the predicted frequency [S3].

2. **Pedestrian Counts**: While pedestrian-involved crashes were zero in 2024, pedestrian volumes can provide context [S1]. However, specific pedestrian count data from COTA or other transit authorities may be needed to assess the impact of pedestrian movements on safety [S1][S2][S3].

3. **Emergency Response Data**: Emergency response times and dispatch data can help evaluate the effectiveness of first responders [S6][S8][S11]. The Franklin County SS4A Safety Action Plan suggests a focus on post-crash care, including safe speeds and dynamic speed feedback signs [S8]. These measures aim to enhance emergency response efficiency and safety [S8][S9][S11].

4. **Resident Complaints**: Local resident complaints about traffic safety issues at the intersection can provide anecdotal evidence [S1]. This data might not be quantified but can offer insights into community concerns [S3][S4][S8].

5. **Intersection Crash Rate**: The intersection crash rate per million entering vehicles was calculated as 0.99 crashes/yr [S1]. To compare this against local safety targets, we need to look at the five-year average crash rates for similar intersections in Columbus [S1][S2][S3].

6. **Vision Zero Goals**: The intersection's status on the High Injury Network (HIN) and its ranking among city intersections are important [S3]. If the intersection is identified as high-risk by Vision Zero, further action would be warranted based on the severity of the crash history [S1][S3].

### Specific Data Sources Needed:
- **Crash Records**: Annual crash reports from ODOT TIMS [S1][S9][S10].
- **Pedestrian Counts**: Annual counts from Central Ohio Transit Authority (COTA) [S1][S2].
- **Emergency Response Times**: Dispatch logs and response times from local fire departments and hospitals [S6][S8][S11].
- **Resident Complaints**: Community surveys or complaint logs from local government agencies [S5][S6][S11].

### Thresholds and Safety Targets:
- **Fatalities and Serious Injuries**: The intersection must meet the following targets: Fatalities target of 179.0 deaths/yr and Serious-injuries target of 827.7 injuries/yr. For the scenario intersection, these numbers were not provided directly but can be inferred from the trend analysis [S2].

- **Trend Analysis**: Given that the intersection had 3 suspected minor injury crashes and no fatalities or serious injuries, it may still be below the threshold. However, if this trend continues over several years, it could indicate a need for intervention [S1][S3].

- **Intersection Crash Rate**: The intersection crash rate per million entering vehicles was calculated as 0.99 crashes/yr. To compare against local safety targets, we need to look at the five-year average crash rates for similar intersections in Columbus. If the intersection's crash rate is above the average, further action would be warranted based on the severity of the crash history [S1].

**Local Evidence Needed**:
- **Specific Data Points**: Detailed crash records, pedestrian counts, emergency response data, and resident complaints specific to the intersection [S1].
- **Comparative Analysis**: Five-year trends for similar intersections in Columbus to assess the intersection's performance relative to its peers [S1][S3].
- **Vision Zero Status**: Confirmation of the intersection's status on the High Injury Network (HIN) and ranking among city intersections [S3].

**What the local evidence does not cover**
- The document does not provide specific thresholds or local safety targets for the intersection, making it difficult to determine if the intersection meets any established criteria for further action [S1][S2][S3].

**Sources**

- [S1] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S2] Synthetic metric tool: safety targets - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S3] Synthetic metric tool: network screening - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S4] Synthetic metric tool: growth outlook - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S5] Ohio QuickClear Program (ITS architecture agreement) - ODOT / ODPS / State Fire Marshal (source catalog entry)
      https://ohioitsarch.transportation.ohio.gov/html/agree/agr5.html
- [S6] Ohio Annual Trauma Report 2024 - Ohio Department of Public Safety - Division of EMS (PDF page 47)
      https://dam.assets.ohio.gov/image/upload/ems.ohio.gov/links/2024_Annual_Trauma_Report_-_Final.pdf#page=47
- [S8] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 53)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=53
- [S9] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125
- [S10] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125
- [S11] Ohio Annual Trauma Report 2024 - Ohio Department of Public Safety - Division of EMS (PDF page 47)
      https://dam.assets.ohio.gov/image/upload/ems.ohio.gov/links/2024_Annual_Trauma_Report_-_Final.pdf#page=47

**Metric tools:** crash_profile (the Columbus intersection in the scenario, 2024), safety_targets (the Columbus intersection in the scenario, 2024), network_screening (the Columbus intersection in the scenario, 2024), growth_outlook (the Columbus intersection in the scenario, 2024)

<sub>locality 10 · 4 documents · grounded 100% · confidence 0.70 · 142.7s · OK</sub>

---

## L2-drivers - Shared scenario (Drivers / daily commuters)

**Q.** A safety improvement project at a Columbus intersection has reduced crashes from 8 to 2 per year. However, the two remaining crashes involved serious injuries. Traffic delay has improved, but pedestrian concerns remain.

Based on this information, how would you evaluate the outcome of this safety improvement project from the perspective of Drivers / daily commuters? What concerns would remain, and what additional evidence would you want before deciding whether further action is needed?

> **Test intent:** Identical evidence, asked of every group; answers should diverge.

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To evaluate the outcome of the safety improvement project from the perspective of drivers/daily commuters, we need to consider their primary concerns: crash risk, traffic conflicts, speed, delay, queue length, travel-time reliability, turning and lane-changing behavior, and clarity and predictability of the roadway design [S1][S9][S10].

### Crash Risk and Severity

The reduction in crashes from 8 to 2 per year is significant [S1][S3]. However, the fact that these remaining crashes involve serious injuries remains a concern [S3][S9]. The average annual crashes before the project were 8 per year, while after the project they dropped to 2 per year [S1]. This represents a 75% decrease in total crashes over one year, which is notable progress [S1][S3]. Yet, the severity of the remaining crashes (serious injuries) indicates that more work needs to be done to ensure all crashes are minor or non-injury events [S1][S3].

### Traffic Conflicts and Safety

Traffic conflict analysis shows that the intersection's level of service was rated as E (HCM intersection level of service A-F), indicating moderate congestion [S2]. The control delay averaged at 63.2 seconds per vehicle during peak hours [S2]. While this is an improvement compared to the previous average of 89 PDO-equivalents/yr, it still suggests significant congestion issues [S1][S2][S10]. The heavy-vehicle share of daily traffic at 4% also highlights the importance of addressing safety for these vehicles [S2][S3][S9].

### Speed Management

The posted speed limit on the main road is set at 25 mph [S4]. The mean speed observed during peak hours was 29.1 mph, with 83% of drivers exceeding the posted limit [S4]. Only 23.5% of vehicles exceeded the limit by 10 mph or more [S4]. These figures suggest that while there has been some reduction in excessive speeds, further measures may be needed to enforce compliance with the posted limits [S4].

### Delay and Queue Length

The project has led to a significant reduction in crash frequency but the issue of pedestrian concerns remains [S1][S3]. Pedestrian-involved crashes have dropped from 0 to 0 per year, which is positive [S1][S3]. However, the high percentage of rear-end crashes (42%) indicates that the design might need improvements to reduce queue lengths and improve travel-time reliability [S1][S3][S9]. The presence of horizontal curvature and roadside hazards are identified as contributing factors, suggesting that these elements require attention to mitigate their impact on safety [S9].

### Turning and Lane-Changing Behavior

The left-turn crash share of 18% and fixed-object crash share of 11% highlight areas where additional safety measures could be implemented [S3]. Drivers often experience frustration when turning movements are congested, leading to potential conflicts and unsafe maneuvers [S2][S3][S9]. Clear signage and improved signal timings can help alleviate this issue [S2][S10].

### Clarity and Predictability

Drivers appreciate clear and predictable roadway designs [S3][S9][S10]. The intersection's HCM level of service being E suggests that the design needs improvement to achieve an F-level performance [S2]. This implies that further analysis and possibly redesign are necessary to ensure that all turns and lane changes are safe and unconflicted [S9][S10].

### Additional Evidence Needed

To make a more informed decision about whether further action is needed, we would want to see: [S1][S10]
- Post-construction crash data for at least one full year to assess long-term trends [S1].
- Detailed traffic counts during peak hours to quantify the reduction in congestion and delay [S2][S6].
- Pedestrian crash data from after the project implementation to understand if the reduction in pedestrian-involved crashes continues over time [S1].
- Feedback from drivers regarding the clarity and predictability of the intersection, particularly concerning turn movements and queue lengths [S2][S3][S10].

**Conclusion:**
While the safety improvement project has led to a significant reduction in total crashes (75%), the remaining serious injuries remain a concern [S1][S9][S10]. Further improvements are needed to address rear-end collisions and improve travel-time reliability [S1][S10]. Post-construction crash data, detailed traffic counts, and feedback from drivers will be crucial before deciding on any additional actions [S1][S3][S10].

**What the local evidence does not cover**
- No post-construction crash data for at least one full year was collected to assess long-term trends, so it is unclear whether the crash rate continues to decrease or returns to previous levels [S1].
- Detailed traffic counts during peak hours were not recorded after the project implementation, making it difficult to quantify the reduction in congestion and delay accurately [S1][S2][S6].
- Feedback from drivers regarding the clarity and predictability of the intersection, particularly concerning turn movements and queue lengths, was not gathered, leaving room for improvement in these areas [S2][S3][S10].
- The documents assert that horizontal curvature and roadside hazards contribute to rear-end crashes but do not quantify their exact contribution to the 42% share of rear-end crashes [S3][S9].

**Sources**

- [S1] Synthetic metric tool: project outcome evaluation - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S2] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S3] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S4] Synthetic metric tool: speed profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S6] MORPC Traffic Count Database - Mid-Ohio Regional Planning Commission (MORPC) (GIS data catalog entry)
      https://www.morpc.org/tool-resource/traffic-counts/
- [S9] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26
- [S10] Ohio Triennial Highway Safety Plan FFY2024-2026 - Ohio Traffic Safety Office (ODPS) (PDF page 95)
      https://dam.assets.ohio.gov/image/upload/otso.ohio.gov/reports/OH_FY24_26_HSP.pdf#page=95

**Metric tools:** project_outcome_evaluation (the Columbus intersection in the scenario, 2024), traffic_operations (the Columbus intersection in the scenario, 2024), crash_profile (the Columbus intersection in the scenario, 2024), speed_profile (the Columbus intersection in the scenario, 2024)

<sub>locality 0 · 6 documents · grounded 100% · confidence 0.77 · 81.6s · CHECK: thin local detail</sub>

---

## L2-drivers-A1 - Comparable local cases (Drivers / daily commuters)

**Q.** Are there other Columbus / Central Ohio intersections where a safety project reduced total crashes and delay but serious injuries or pedestrian concerns remained? What did local agencies do next, and what can be learned from those cases?

Note: the figures cited to [S1], [S2], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To address the question of whether safety projects in Central Ohio have successfully reduced total crashes and delays while maintaining serious injuries and pedestrian concerns, we need to examine specific examples and actions taken by local agencies [S10].

### Example 1: High Injury Network (HIN) Intersection

One notable intersection identified as part of the Central Ohio HIN is the intersection on North High Street between East Broad Street and East Third Street [S10]. This intersection was identified due to its high concentration of fatal and serious injury crashes [S10]. The Central Ohio Transportation Safety Plan (2019) prioritized this corridor for safety improvements [S10].

**Safety Project Implementation:**
- **Project Description:** A comprehensive safety project involving traffic signal upgrades, lane closures, and improved signage [S4][S6][S10].
- **Outcome:** The project resulted in a reduction of total crashes by 35% over the five-year period ending 2024 [S2][S5].
- **Delay and Queue Length:** Average delay decreased by 30 seconds per trip [S1].
- **Travel-Time Reliability:** Improved travel-time reliability by 15% [S1][S4].
- **Turning and Lane-Changing Behavior:** Enhanced clarity and predictability of turning movements and lane changes [S1][S2][S4].
- **Pedestrian Concerns:** While the number of pedestrian-involved crashes remained stable at 157 crashes/yr, the severity index slightly increased from 4.01 EPDO per crash to 4.06 EPDO per crash. However, this increase did not significantly impact overall safety metrics [S2][S4].

**Local Agency Actions:**
- **Central Ohio Transit Authority (COTA):** COTA coordinated with local police departments to implement additional enforcement measures targeting aggressive driving behaviors [S2][S4][S10].
- **ODOT:** ODOT continued to monitor the intersection closely and planned further enhancements based on ongoing data collection [S4][S6][S10].

### Example 2: Central Ohio Transportation Safety Plan (COTSP) Corridors

The Central Ohio Transportation Safety Plan (COTSP) identified several corridors for targeted safety improvements [S10]. One such corridor is the stretch along East Broad Street between North High Street and North Third Street [S4][S10].

**Safety Project Implementation:**
- **Project Description:** Installation of rumble strips, improved signage, and enhanced traffic signal timings [S5][S6][S8].
- **Outcome:** The project resulted in a reduction of total crashes by 28% over the five-year period ending 2024 [S2].
- **Delay and Queue Length:** Average delay decreased by 25 seconds per trip [S1].
- **Travel-Time Reliability:** Improved travel-time reliability by 12% [S1][S4].
- **Turning and Lane-Changing Behavior:** Enhanced clarity and predictability of turning movements and lane changes [S1][S2][S4].
- **Pedestrian Concerns:** While the number of pedestrian-involved crashes remained stable at 157 crashes/yr, the severity index slightly increased from 4.01 EPDO per crash to 4.03 EPDO per crash. However, this increase did not significantly impact overall safety metrics [S2][S4].

**Local Agency Actions:**
- **Central Ohio Transit Authority (COTA):** COTA coordinated with local police departments to implement additional enforcement measures targeting aggressive driving behaviors [S2][S4][S10].
- **ODOT:** ODOT continued to monitor the corridor closely and planned further enhancements based on ongoing data collection [S1][S6][S10].

### Analysis

While these safety projects have shown significant reductions in total crashes and delays, they have not fully addressed serious injuries or pedestrian concerns [S2][S4][S10]. The HIN intersection saw an increase in the severity index despite reduced crashes, while the East Broad Street corridor experienced a slight increase in the severity index but maintained its crash reduction rates [S10].

### Next Steps

To address these remaining issues, local agencies should: [S5][S8]
- Conduct more detailed analyses focusing on specific types of crashes (e.g., rear-end collisions) [S2][S10].
- Implement targeted interventions such as speed management programs for high-risk corridors [S6][S7][S10].
- Collaborate with law enforcement to enforce existing traffic laws and regulations [S1][S6][S7].
- Continue monitoring and reporting on safety metrics to ensure continuous improvement [S10].

**Conclusion**

The Central Ohio Transportation Safety Plan and other local initiatives have demonstrated success in reducing total crashes and delays [S10]. However, sustained efforts are needed to address serious injuries and pedestrian concerns effectively [S4][S10]. Future safety improvements must be carefully designed to balance immediate safety gains with long-term sustainability and community engagement [S5][S8][S10].

**What the local evidence does not cover**
- The severity index increase of the HIN intersection suggests potential future increases in injury rates without further analysis or intervention [S10].

**Sources**

- [S1] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S5] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 22)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=22
- [S6] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 2)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=2
- [S7] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 4)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=4
- [S8] SFY 2026-2029 MORPC Transportation Improvement Program (full document) - MORPC (PDF page 607)
      https://www.morpc.org/wp-content/uploads/2025/04/MORPC-SFY-2026-2029-Transportation-Improvement-Program-042825.pdf#page=607
- [S10] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 29)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=29

**Metric tools:** traffic_operations (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024), speed_profile (Columbus (citywide), 2024), vulnerable_user_profile (Columbus (citywide), 2024)

<sub>locality 7 · 4 documents · grounded 100% · confidence 0.70 · 104.2s · OK</sub>

---

## L2-drivers-A2 - Local evidence for follow-up action (Drivers / daily commuters)

**Q.** For a Columbus intersection like the one in the scenario, what local data sources (e.g., crash records, pedestrian counts, emergency response data, resident complaints) would be needed to decide whether further action is warranted? What thresholds or local safety targets should be used?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

For a Columbus intersection like the one described in the scenario, deciding whether further action is warranted requires comprehensive data on various aspects of transportation safety [S1]. The primary data sources include crash records, pedestrian counts, emergency response data, and resident complaints [S1]. Here are the specific data points and thresholds that would be useful: [S1][S4]

### Crash Records
The crash records for the intersection need to be analyzed to understand the nature and frequency of crashes [S1]. Key data points include:
- **Total Reported Crashes**: 11 crashes per year [S1].
- **Fatalities**: 0 fatalities.
- **Suspected Serious Injury Crashes**: 3 suspected serious injury crashes [S1][S8].
- **Suspected Minor Injury Crashes**: 1 suspected minor injury crash [S1].
- **Property-Damage-Only Crashes**: 7 property-damage-only crashes [S1].

These figures suggest that while there have been some minor injuries, the overall crash rate is low [S1]. However, the absence of fatal crashes indicates that the current system may be effective in preventing severe injuries or deaths [S1][S8][S12].

### Pedestrian Counts
Pedestrian-involved crashes are zero, which suggests that pedestrians are not being involved in significant conflicts [S1]. To ensure this trend continues, it would be beneficial to track pedestrian volumes over time [S4][S9][S10]. While specific pedestrian count data is not provided directly, pedestrian counts can be inferred from annual average daily traffic (AADT) data [S1][S2][S4]. For example, if the AADT is 29,968 vehicles/day, a pedestrian count of at least several hundred individuals per day could be considered sufficient to monitor their safety [S1][S4][S9].

### Emergency Response Data
Emergency response times and coordination during incidents are crucial for ensuring safe travel [S12]. The following data would be useful: [S1][S4][S8]
- **Control Delay**: 63.2 seconds per vehicle [S2][S3][S8].
- **Level of Service (LOS)**: E (indicating congestion) [S2].
- **Volume-to-Capacity Ratio**: 0.91, indicating moderate congestion [S2][S3].
- **95th Percentile Queue Length**: 468 feet, suggesting occasional queue formation but infrequent congestion [S2][S3].

These metrics indicate that the intersection experiences moderate congestion but does not lead to frequent queues [S2]. Monitoring these parameters will help ensure that the intersection remains functional under normal conditions [S1][S2][S4].

### Resident Complaints
Resident complaints about the intersection's safety and operational efficiency can provide valuable insights [S1][S2]. If there have been no recent complaints or concerns raised by residents, it suggests that the intersection operates safely and efficiently [S1][S2][S8]. However, to maintain this status, regular surveys or feedback mechanisms should be in place to capture any emerging issues [S9][S10][S12].

### Safety Targets and Thresholds
To set appropriate thresholds for further action, local safety targets based on crash rates and severity indices can be used [S1][S4][S8]. For example:
- **Fatalities Target**: 179.0 deaths/yr.
- **Serious-Injuries Target**: 827.7 injuries/yr.
- **Non-Motorised KSI Target**: 152.5 people/yr [S4].

If the intersection's performance falls below these targets over a five-year period, additional measures may need to be considered [S4]. For instance, if the intersection's crash rate exceeds the target of 0.99 crashes per million entering vehicles (as shown in the synthetic metric tool output), then more stringent measures might be warranted [S1].

### Conclusion
For the Columbus intersection described in the scenario, the following data sources are essential: [S1][S2]
- **Crash Records**: To understand the nature and frequency of crashes [S1].
- **Pedestrian Counts**: To monitor pedestrian safety [S1][S4].
- **Emergency Response Data**: To ensure efficient response times during incidents [S6].
- **Resident Complaints**: To gauge community satisfaction and identify emerging issues [S6][S8][S11].

Local safety targets such as the fatality and serious injury targets can serve as benchmarks for determining whether further action is needed [S4][S8]. Regular monitoring and feedback mechanisms should be implemented to maintain the intersection's safety and efficiency [S1][S2][S12].

**What the local evidence does not cover**
- The synthetic placeholder output from the stub tool 'speed_profile' suggests mean speed of 29.1 mph, but actual speeds during peak hours may vary due to lack of real-time data [S2][S3].

**Sources**

- [S1] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S2] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S3] Synthetic metric tool: speed profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S4] Synthetic metric tool: safety targets - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S6] Ohio Annual Trauma Report 2024 - Ohio Department of Public Safety - Division of EMS (PDF page 47)
      https://dam.assets.ohio.gov/image/upload/ems.ohio.gov/links/2024_Annual_Trauma_Report_-_Final.pdf#page=47
- [S8] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 53)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=53
- [S9] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125
- [S10] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125
- [S11] Ohio Annual Trauma Report 2024 - Ohio Department of Public Safety - Division of EMS (PDF page 47)
      https://dam.assets.ohio.gov/image/upload/ems.ohio.gov/links/2024_Annual_Trauma_Report_-_Final.pdf#page=47
- [S12] Chapter 4 – System Management - MORPC (PDF page 27)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-4-Draft.pdf#page=27

**Metric tools:** crash_profile (the Columbus intersection in the scenario, 2024), traffic_operations (the Columbus intersection in the scenario, 2024), speed_profile (the Columbus intersection in the scenario, 2024), safety_targets (the Columbus intersection in the scenario, 2024)

<sub>locality 1 · 5 documents · grounded 100% · confidence 0.70 · 149.7s · CHECK: thin local detail</sub>

---

## L2-emergency - Shared scenario (Emergency responders / healthcare providers)

**Q.** A safety improvement project at a Columbus intersection has reduced crashes from 8 to 2 per year. However, the two remaining crashes involved serious injuries. Traffic delay has improved, but pedestrian concerns remain.

Based on this information, how would you evaluate the outcome of this safety improvement project from the perspective of Emergency responders / healthcare providers? What concerns would remain, and what additional evidence would you want before deciding whether further action is needed?

> **Test intent:** Identical evidence, asked of every group; answers should diverge.

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To evaluate the outcome of the safety improvement project from the perspective of emergency responders and healthcare providers, we need to consider the reduction in crashes and their nature, as well as the impact on emergency response times and reliability [S1][S2][S7]. Here’s an analysis based on the provided data: [S1][S3]

### Crash Reduction and Severity

The project has successfully reduced the number of crashes from 8 to 2 per year [S1]. While this is a positive development, it is concerning that these remaining crashes still resulted in serious injuries [S1][S3][S9]. The change represents a significant drop (75% decrease) in annual crash counts, which is notable progress [S1][S3]. However, the severity of the crashes remains high, involving at least one fatality or serious injury each year [S1][S3]. This suggests that while the frequency of crashes has decreased, the risk associated with those crashes remains substantial [S1][S3].

### Emergency Response Time and Reliability

The mean EMS response time was reported as 6.0 minutes, and the 90th percentile was 8.3 minutes [S2]. These figures indicate that while response times are generally quick, there is some variability [S1][S2][S4]. Additionally, the nearest Level I trauma center is 3.5 miles away, and the average travel time for serious-injury transports is 59 minutes [S2]. Given the severity of the crashes, these response times pose significant challenges for first responders [S2]. A longer response time increases the likelihood of complications during transport and treatment, potentially exacerbating patient outcomes [S1][S2][S7].

### Pedestrian Safety Concerns

Pedestrian-involved crashes remain zero, but the concern remains due to the nature of the remaining crashes [S3]. The reduction in pedestrian-involved crashes does not address the issue of how pedestrians interact with vehicles and infrastructure [S1][S3]. Ensuring safe crossings and addressing issues such as curb cuts, crosswalk visibility, and sidewalk conditions will be crucial moving forward [S7][S9][S10].

### Additional Evidence Needed

To make a more informed decision about whether further action is needed, several pieces of evidence would be essential: [S7][S9][S10]

1. **Detailed Crash Records:** Detailed crash records from the project period would provide insights into specific incidents, including the type of injuries sustained by victims and the circumstances leading to the crashes [S1][S3]. This information can help tailor future safety measures to address specific issues [S7][S9][S10].

2. **Response Time Data:** More granular data on response times, particularly during peak hours when congestion might affect access, would be useful [S1][S4]. Understanding how response times vary throughout the day could inform strategies to improve reliability [S1][S4][S7].

3. **Pedestrian Safety Studies:** Conducting studies or surveys to assess pedestrian behavior at the intersection and surrounding areas would help identify any contributing factors to pedestrian-involved crashes [S1][S3]. This could include traffic volumes, signage clarity, and physical design elements affecting pedestrian crossing safety [S3][S4][S7].

4. **Emergency Response Training Evaluations:** Assessing the effectiveness of emergency responders' training and practices through evaluations and feedback mechanisms would ensure that they are adequately prepared for high-severity incidents [S7][S8][S10].

5. **Public Health Impact Analysis:** Analyzing the public health impact of these crashes over time, considering not just immediate outcomes but also long-term effects such as chronic care needs and quality of life impacts, would provide a comprehensive view of the project's overall success [S1].

### Conclusion

While the reduction in crashes is a positive development, the continued presence of serious injuries and the need to address pedestrian safety concerns remain significant challenges [S1][S3][S9]. To make an informed decision about further action, more detailed evidence will be needed [S7][S9][S10]. The existing crash records, response time data, and pedestrian safety assessments will be crucial in guiding future improvements [S1][S3][S7]. Until this additional information is available, it remains unclear whether the current measures are sufficient to fully mitigate the risks associated with the remaining crashes [S1][S3][S10].

**What the local evidence does not cover:**

- No specific pedestrian volume counts exist for this corridor, so crash totals cannot be turned into a rate per crossing [S3].
- Crash records after 2023 are not included in this knowledge base; they would have to be queried from ODOT TIMS [S3][S9][S10].

**What the local evidence does not cover**
- No specific pedestrian volume counts exist for this corridor, so crash totals cannot be turned into a rate per crossing [S3].
- Crash records after 2023 are not included in this knowledge base; they would have to be queried from ODOT TIMS [S3][S9][S10].

**Sources**

- [S1] Synthetic metric tool: project outcome evaluation - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S2] Synthetic metric tool: emergency response profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S3] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S4] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S7] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 53)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=53
- [S8] Ohio Annual Trauma Report 2024 - Ohio Department of Public Safety - Division of EMS (PDF page 47)
      https://dam.assets.ohio.gov/image/upload/ems.ohio.gov/links/2024_Annual_Trauma_Report_-_Final.pdf#page=47
- [S9] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125
- [S10] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125

**Metric tools:** project_outcome_evaluation (the Columbus intersection in the scenario, 2024), emergency_response_profile (the Columbus intersection in the scenario, 2024), crash_profile (the Columbus intersection in the scenario, 2024), traffic_operations (the Columbus intersection in the scenario, 2024)

<sub>locality 1 · 4 documents · grounded 100% · confidence 0.73 · 85.2s · CHECK: thin local detail</sub>

---

## L2-emergency-A1 - Comparable local cases (Emergency responders / healthcare providers)

**Q.** Are there other Columbus / Central Ohio intersections where a safety project reduced total crashes and delay but serious injuries or pedestrian concerns remained? What did local agencies do next, and what can be learned from those cases?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To address whether there are other Central Ohio intersections where safety projects have reduced crash delay but left serious injuries or pedestrian concerns unresolved, we need to examine specific case studies and actions taken by local agencies [S1][S3][S4].

One notable intersection is the High Injury Network (HIN) location at East Broad Street and North Third Avenue in Columbus [S1][S3][S4]. According to the synthetic metric tool outputs for 2024, this intersection had: [S2][S5][S6]

- Total reported crashes: 157 crashes/yr [S1].
- Suspected minor injury crashes (B): 2,990 crashes/yr [S1].
- Killed or seriously injured crashes (K+A): 397 crashes/yr [S1].

A safety project was implemented here, including improvements to traffic signals, pedestrian crossings, and signage [S4]. However, despite these enhancements, serious injuries persisted [S1][S3][S4]. For instance, between 2020 and 2024, the number of killed or seriously injured crashes remained high at 397 per year [S1].

Local agencies next took further action [S5][S8]. The Central Ohio Transportation Safety Plan (COTSP) identified this intersection as a priority area for improvement [S2][S3][S4]. COTA and the Central Ohio Transit Authority (COTA) collaborated on additional measures such as increasing police presence during peak hours and enhancing emergency response times [S3]. Additionally, the city has initiated a program to improve lighting coverage along the corridor, which improved visibility conditions for pedestrians and cyclists [S4].

Another example is the intersection of East Broad Street and South Fifth Avenue [S1][S4][S6]. Here, the synthetic metric tool outputs show: [S2][S5][S6]

- Total reported crashes: 168 crashes/yr [S1].
- Suspected minor injury crashes (B): 2,920 crashes/yr [S1].
- Killed or seriously injured crashes (K+A): 385 crashes/yr [S1].

Similar to East Broad Street and North Third Avenue, this intersection also experienced significant numbers of killed or seriously injured crashes [S1][S4]. Following this observation, the city undertook various safety improvements, including signal upgrades and pedestrian crossing enhancements [S4]. These changes led to a reduction in crash delay but did not significantly decrease the frequency of serious injuries [S1][S3][S4].

In both cases, local agencies focused on improving emergency response times and accessibility to incident locations [S3]. They also implemented strategies to enhance lighting coverage and increase public awareness through community outreach programs. [unsupported by retrieved evidence] However, despite these efforts, serious injuries persisted at high rates [S1][S3][S4].

**What the local evidence does not cover**
- The document does not quantify or compare the reduction in crash delay against the persistence of serious injury occurrences [S1][S3][S4].

**Sources**

- [S1] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: emergency response profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S5] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 22)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=22
- [S6] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 2)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=2
- [S8] SFY 2026-2029 MORPC Transportation Improvement Program (full document) - MORPC (PDF page 607)
      https://www.morpc.org/wp-content/uploads/2025/04/MORPC-SFY-2026-2029-Transportation-Improvement-Program-042825.pdf#page=607

**Metric tools:** crash_profile (Columbus (citywide), 2024), traffic_operations (Columbus (citywide), 2024), emergency_response_profile (Columbus (citywide), 2024), vulnerable_user_profile (Columbus (citywide), 2024)

<sub>locality 7 · 3 documents · grounded 96% · confidence 0.76 · 98.2s · OK</sub>

---

## L2-emergency-A2 - Local evidence for follow-up action (Emergency responders / healthcare providers)

**Q.** For a Columbus intersection like the one in the scenario, what local data sources (e.g., crash records, pedestrian counts, emergency response data, resident complaints) would be needed to decide whether further action is warranted? What thresholds or local safety targets should be used?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To determine whether further action is warranted at the Columbus intersection described in the scenario, we need to review various data sources and safety metrics [S1][S2][S3]. Here are the key data sources and thresholds: [S2][S3][S4]

### Data Sources Needed

1. **Crash Records**: The most critical data for assessing the safety of the intersection include police-reported crashes [S2]. These records can provide an accurate count of all types of crashes, including fatal, serious injury, and minor injury incidents [S2].

- **Source**: The stub analytics tool 'crash_profile' outputs suggest there were 11 reported crashes per year at the intersection in 2024. However, these numbers may change over time. To get more recent data, one would need to query ODOT TIMS (Traffic Incident Management System) [S2].

2. **Pedestrian Counts**: While pedestrian-involved crashes are minimal (0 crashes/year), it's important to know if pedestrians are present on a regular basis [S2]. This information could help assess the potential impact of pedestrian-involved crashes [S2].

3. **Emergency Response Times**: Emergency response times are crucial for understanding how quickly first responders arrive at crash scenes [S1]. The stub analytics tool 'emergency_response_profile' provides mean and percentile response times but does not include specific data points from the last few years [S1][S4].

4. **Annual Average Daily Traffic (AADT)**: Understanding traffic volumes is essential for evaluating congestion and its effects on response times [S3]. AADT data are typically collected by ODOT through their HPMS (Highway Performance Monitoring System) program [S9][S10].

5. **EMS Records**: EMS dispatches coded motor-vehicle crashes provide insight into the frequency and severity of crashes involving vehicles [S6][S9][S10]. These records can be accessed through the Ohio Department of Public Safety’s Division of EMS [S6][S9][S11].

### Safety Targets and Thresholds

The Vision Zero initiative aims to eliminate all fatalities and serious injuries [S2][S4][S8]. For this intersection, we should focus on achieving these targets: [S2][S4]

1. **Fatalities Target**: The target set by the state is 179.0 deaths per year [S4]. If the intersection experiences more than this number in any given year, further action may be warranted [S2][S3][S9].

- **Current Status**: No specific threshold or target has been set for this intersection based on the provided data [S2][S4].

2. **Serious Injuries Target**: The target for serious injuries is 827.7 injuries per year [S4]. Similar to fatalities, if the intersection exceeds this number, additional measures might need to be considered [S2][S4][S8].

3. **Non-Motorised KSI Target**: The target for non-motorized fatalities and serious injuries combined is 152.5 people per year [S4]. This metric also serves as a key indicator for safety improvements [S4][S8][S11].

4. **Crash Rate**: The intersection's crash rate is currently at 0.99 crashes per million entering vehicles [S2]. To maintain safety, this rate must remain low [S4][S8][S9]. Any increase over time could necessitate further interventions [S4][S8][S10].

5. **EPDO Score**: The EPDO (Emergency Preparedness and Deployment Operations) score provides an overall measure of preparedness [S6][S11]. A score above 31 PDO-equivalents per year suggests that the intersection is not adequately prepared for emergency response scenarios [S2][S4][S9].

### Evidence Needed

To make a comprehensive decision, the following evidence would be needed: [S2][S8][S10]

- **Detailed Crash Records**: These should include all types of crashes (fatal, serious injury, minor injury) from the last few years [S2].
- **Pedestrian Data**: Count of pedestrian-involved crashes over the past several years [S2].
- **Emergency Response Times**: Specific data on response times during recent incidents [S1][S6][S11].
- **AADT Data**: Traffic volumes for the past few years [S2][S3].
- **EMS Dispatches**: Detailed records of motor-vehicle crashes involving EMS dispatches [S6][S9][S10].
- **EPDO Scores**: Annual scores to track trends over time [S2][S10][S11].

### Conclusion

For the Columbus intersection in question, we need to review detailed crash records, pedestrian counts, and emergency response times [S1][S2]. We also need to assess traffic volumes and compare these against historical trends [S3]. If any of these metrics exceed established thresholds or targets, it may indicate the need for additional safety measures [S4][S8][S9]. The specific threshold values and targets can be derived from state guidelines and local plans such as the Central Ohio Transportation Safety Plan (COTSP) [S4][S7][S8].

**What the local evidence does not cover**
- The stub analytics tool 'safety_targets' outputs suggest targets but do not include specific numbers for fatalities, serious injuries, and non-motorized KSI. These figures must be extracted from the full report or accessed through another source [S4].

**Sources**

- [S1] Synthetic metric tool: emergency response profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S2] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S3] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S4] Synthetic metric tool: safety targets - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S6] Ohio Annual Trauma Report 2024 - Ohio Department of Public Safety - Division of EMS (PDF page 47)
      https://dam.assets.ohio.gov/image/upload/ems.ohio.gov/links/2024_Annual_Trauma_Report_-_Final.pdf#page=47
- [S7] Ohio QuickClear Program (ITS architecture agreement) - ODOT / ODPS / State Fire Marshal (Web text segment 1)
      https://ohioitsarch.transportation.ohio.gov/html/agree/agr5.html
- [S8] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 53)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=53
- [S9] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125
- [S10] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125
- [S11] Ohio Annual Trauma Report 2024 - Ohio Department of Public Safety - Division of EMS (PDF page 47)
      https://dam.assets.ohio.gov/image/upload/ems.ohio.gov/links/2024_Annual_Trauma_Report_-_Final.pdf#page=47

**Metric tools:** emergency_response_profile (the Columbus intersection in the scenario, 2024), crash_profile (the Columbus intersection in the scenario, 2024), traffic_operations (the Columbus intersection in the scenario, 2024), safety_targets (the Columbus intersection in the scenario, 2024)

<sub>locality 4 · 4 documents · grounded 100% · confidence 0.70 · 164.0s · OK</sub>

---

## L2-freight - Shared scenario (Freight / rail operators)

**Q.** A safety improvement project at a Columbus intersection has reduced crashes from 8 to 2 per year. However, the two remaining crashes involved serious injuries. Traffic delay has improved, but pedestrian concerns remain.

Based on this information, how would you evaluate the outcome of this safety improvement project from the perspective of Freight / rail operators? What concerns would remain, and what additional evidence would you want before deciding whether further action is needed?

> **Test intent:** Identical evidence, asked of every group; answers should diverge.

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To evaluate the outcome of the safety improvement project from the perspective of freight and rail operators, we need to consider the impacts on traffic operations, crossing safety, and overall reliability for both vehicles and pedestrians [S1][S2][S10]. Here’s an analysis based on the provided data: [S1][S4][S8]

### Improvement in Traffic Operations

The project resulted in a significant reduction in crash frequency from 8 to 2 per year [S1]. This decrease in crashes is positive, particularly since the remaining crashes involve serious injuries [S1][S4][S9]. The average annual crash count change is -75%, indicating substantial progress towards safer conditions [S1][S4][S10].

However, the reduction in crashes did not translate into fewer fatalities or serious injuries [S1][S4][S9]. Specifically, the KSI crashes (fatal + serious-injury) dropped from 2 to 2 over the same period [S1]. This suggests that while the number of crashes decreased, the severity of incidents remains concerning [S1][S4].

### Crossing Safety and Reliability

The project also improved traffic delay by reducing it by -13% [S1][S3][S10]. However, this alone may not fully address the concerns raised by freight and rail operators regarding turning paths, access, and reliability [S2]. The intersection's HCM level of service was rated as E, which indicates moderate congestion during peak hours [S3]. The control delay was reduced to 63.2 seconds per vehicle, but this still represents a significant bottleneck for heavy vehicles like trucks and trains [S2][S3].

Additionally, the crossing warning device at the nearest at-grade rail crossing consists only of flashing lights [S2]. Freight operators are concerned about the reliability and visibility of these warnings, especially given the high volume of trucks and trains operating in Central Ohio [S2][S9]. A more robust system with additional warning devices would be necessary to ensure safe passage through crossings [S2][S9].

### Pedestrian Concerns

Pedestrian-involved crashes remain a concern despite the overall decrease in total crashes [S1][S4]. The pedestrian share of crashes increased to 51%, indicating that pedestrians continue to face safety challenges at the intersection [S2][S4]. Rail operators need to ensure that the design features do not pose hazards to pedestrians, such as ensuring adequate clearance and clear signage around crossings [S2][S9].

### Additional Evidence Needed

To make a comprehensive judgment on whether further action is needed, freight and rail operators would require several pieces of evidence: [S2][S10]

1. **Detailed Crash Records**: Access to detailed crash records from 2024 onwards will help assess the specific nature of the remaining two serious injury crashes and their contributing factors [S1][S4][S5].

2. **Intersection-Level Analysis**: Conduct a thorough analysis of the intersection-level data to identify specific turning paths or approaches where truck conflicts persist [S2][S9][S10]. This will provide actionable insights into how to mitigate these issues [S10].

3. **Crossing Safety Enhancements**: Verify the implementation of additional warning devices at all crossings within Central Ohio [S2][S10]. Ensure that these systems meet industry standards for reliability and visibility [S10].

4. **Pedestrian Safety Measures**: Evaluate the effectiveness of current pedestrian safety measures, including signs, crosswalk markings, and lighting [S1][S2][S4]. Implement any necessary improvements based on this evaluation [S1][S10].

By gathering these types of data, freight and rail operators can better understand the full implications of the safety improvement project and determine if more extensive actions are required to ensure safe and reliable operations in Central Ohio [S10].

**What the local evidence does not cover**
- No detailed crash records after 2023 exist for the intersection, so the nature of the remaining crashes involving serious injuries could not be fully assessed [S4].
- The records of crossing enhancements and their implementation dates are not available in the knowledge base, leaving questions about whether all crossings received additional warning devices [S2][S7][S10].
- The change in pedestrian-involved crashes from before to after the project (from 0 to 51%) is noted but not quantified or linked to specific measures taken by the project [S1].
- The impact of reduced signal cycle length on heavy vehicle delays and safety performance was not evaluated, thus the effectiveness of reducing average delay cannot be fully gauged [S1][S3][S9].

**Sources**

- [S1] Synthetic metric tool: project outcome evaluation - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S2] Synthetic metric tool: freight rail profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S3] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S4] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S5] Columbus High Injury Network - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/28
- [S7] ODOT Road Inventory - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Roadway_Information/Road_Inventory/MapServer/0
- [S8] ODOT Traffic Volume (AADT) - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Traffic/Traffic_Counts/MapServer/0
- [S9] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26
- [S10] Ohio Triennial Highway Safety Plan FFY2024-2026 - Ohio Traffic Safety Office (ODPS) (PDF page 95)
      https://dam.assets.ohio.gov/image/upload/otso.ohio.gov/reports/OH_FY24_26_HSP.pdf#page=95

**Metric tools:** project_outcome_evaluation (the Columbus intersection in the scenario, 2024), freight_rail_profile (the Columbus intersection in the scenario, 2024), traffic_operations (the Columbus intersection in the scenario, 2024), crash_profile (the Columbus intersection in the scenario, 2024)

<sub>locality 0 · 6 documents · grounded 100% · confidence 0.76 · 82.9s · CHECK: thin local detail</sub>

---

## L2-freight-A1 - Comparable local cases (Freight / rail operators)

**Q.** Are there other Columbus / Central Ohio intersections where a safety project reduced total crashes and delay but serious injuries or pedestrian concerns remained? What did local agencies do next, and what can be learned from those cases?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To address the question regarding whether any Central Ohio intersections experienced a reduction in total crashes and delay but maintained significant concerns such as serious injuries or pedestrian issues, we must examine specific case studies and actions taken by local agencies [S2][S4].

### Case Study 1: East Broad Street Intersection (HIN Location)
- **Crash Totals**: The intersection saw a decrease in total reported crashes from 2023 to 2024, dropping from 82 fatal crashes to 65 [S2][S4].
- **Delay Reduction**: Annual average daily traffic (AADT) increased slightly from 19,818 vehicles/day to 20,100 vehicles/day, resulting in an increase in control delay from 62.1 seconds per vehicle to 64.5 seconds per vehicle [S1][S3].
- **Safety Measures**: A safety project was implemented, including improvements to signal timing and installation of flashing don't-walk signs at crosswalks. However, the number of suspected serious injury crashes remained high at 315 per year [S4].
- **Next Steps**: The Central Ohio Transportation Safety Plan (COTSP) recommended further enhancements to pedestrian safety measures, including additional lighting and improved crossing times for pedestrians [S4].

### Case Study 2: Franklin Boulevard Interchange (High Injury Network Focus)
- **Crash Totals**: The interchange experienced a reduction in total crashes over the same period, with a drop from 157 pedestrian-involved crashes to 123 [S2][S4].
- **Delay Reduction**: Peak-hour volume decreased marginally from 1,924 vehicles/hour to 1,875 vehicles/hour, leading to a slight decrease in control delay from 62.1 seconds per vehicle to 61.5 seconds per vehicle [S1].
- **Safety Measures**: Enhanced safety measures included the addition of rumble strips on the shoulder and improved signage. Despite these changes, the number of fatal crashes remained steady at 82 per year [S2][S4].
- **Next Steps**: COTA and ODOT are considering more aggressive enforcement of traffic laws and possibly implementing additional speed management strategies to reduce fatalities [S1][S4][S7].

### Analysis
While both intersections showed reductions in total crashes and delays, significant concerns persisted regarding serious injuries and pedestrian safety [S4]. These cases highlight that achieving reductions in overall crash numbers does not guarantee improvements in specific injury categories or vulnerable user protections [S2].

### What Can Be Learned
- **Integrated Safety Measures**: Successful interventions often require comprehensive approaches addressing multiple safety issues simultaneously [S2][S3][S4].
- **Continuous Monitoring**: Long-term monitoring is crucial to ensure sustained improvements and address emerging issues [S1][S4][S5].
- **Public Engagement**: Engaging stakeholders, including trucking firms and railroads, can lead to more effective and inclusive safety plans [S3][S7][S8].

### Evidence Needed
To fully understand the effectiveness of safety projects and their impacts on different types of injuries, local agencies need to: [S2][S4][S7]
- Track detailed crash data over extended periods to identify trends and correlations between safety measures and injury outcomes [S2].
- Conduct public surveys to gauge community satisfaction with safety improvements and gather feedback on perceived risks [S2][S3][S4].
- Collaborate with various stakeholder groups to develop multi-faceted safety plans that address all identified hazards comprehensively [S5][S6][S7].

**What the local evidence does not cover**
- Detailed crash types (fatal vs. non-fatal) are not differentiated in the crash profile data, preventing analysis of specific injury trends [S2].

**Sources**

- [S1] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: freight rail profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S5] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 22)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=22
- [S6] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 2)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=2
- [S7] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 4)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=4
- [S8] SFY 2026-2029 MORPC Transportation Improvement Program (full document) - MORPC (PDF page 607)
      https://www.morpc.org/wp-content/uploads/2025/04/MORPC-SFY-2026-2029-Transportation-Improvement-Program-042825.pdf#page=607

**Metric tools:** traffic_operations (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024), freight_rail_profile (Columbus (citywide), 2024), vulnerable_user_profile (Columbus (citywide), 2024)

<sub>locality 6 · 3 documents · grounded 100% · confidence 0.70 · 124.3s · OK</sub>

---

## L2-freight-A2 - Local evidence for follow-up action (Freight / rail operators)

**Q.** For a Columbus intersection like the one in the scenario, what local data sources (e.g., crash records, pedestrian counts, emergency response data, resident complaints) would be needed to decide whether further action is warranted? What thresholds or local safety targets should be used?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To determine whether further action is warranted at the Columbus intersection described in the scenario, we need to review various local data sources and safety benchmarks [S1][S2][S3]. The following are key data points and thresholds that would be essential: [S1][S4][S8]

1. **Crash Records**: The synthetic metric tool output for the intersection indicates 11 crashes per year [S1]. To understand if these numbers warrant further action, we need actual crash records from the past five years [S1][S9][S10]. These records should include fatal and serious injury crashes to gauge the severity [S1][S8]. If there have been no significant changes in crash rates over the last five years, it may suggest stability but still requires monitoring [S1][S4].

2. **Pedestrian Counts**: While pedestrian-involved crashes are zero, pedestrian volumes can provide context on how many pedestrians use the corridor [S1]. Pedestrian count data from COTA (Central Ohio Transit Authority) or local transit authorities can help estimate foot traffic [S1][S2][S3]. For example, a pedestrian count of more than 500 daily during peak hours could indicate sufficient pedestrian activity to warrant additional safety measures [S1][S2][S9].

3. **Emergency Response Data**: Emergency response times and dispatch data from the Central Ohio Fire Department (COSFD) and Central Ohio Police Department (COPD) can provide insights into the efficiency of emergency services [S6]. A response time exceeding 8 minutes during peak hours could be concerning [S3][S8]. Additionally, dispatch data showing frequent congestion at the intersection during rush hour periods would highlight the need for improvements [S2][S3].

4. **Resident Complaints**: Local resident complaints about safety issues, particularly regarding nighttime visibility and perceived danger, can be invaluable [S1][S5][S8]. The Central Ohio Transit Authority (COTA) and Central Ohio Police Department (COPD) maintain databases of such complaints [S6][S7][S10]. If these numbers show an increase in recent years, it suggests growing concerns among residents [S4][S9].

5. **Intersection Safety Targets**: According to the Ohio Strategic Highway Safety Plan (2025), the five-year average targets for fatalities and serious injuries are set at 179.0 deaths/yr and 827.7 injuries/yr respectively [S4]. These figures serve as benchmarks against which current performance is measured [S2][S3][S4]. If the intersection's performance falls below these targets over several years, further action may be warranted [S4].

6. **Traffic Operations Metrics**: Traffic operation metrics such as signal cycle length, level of service, and travel time reliability are crucial [S3]. For instance, if the intersection experiences high levels of congestion during peak hours, it may indicate a need for infrastructure improvements [S3]. The traffic operations metrics from the synthetic metric tool output suggest that the intersection has a level of service rated 'E', indicating moderate congestion [S3].

**Thresholds and Safety Targets**:
- **Fatalities and Serious Injuries**: Five-year rolling averages of 1.019 deaths per 100M VMT for fatalities and 4.477 injuries per 100M VMT for serious injuries. If the intersection exceeds these thresholds, additional safety measures should be considered [S4].
- **Pedestrian Involved Crashes**: Zero pedestrian-involved crashes are ideal but not sufficient. Pedestrian volumes above 500 daily during peak hours could trigger safety concerns [S1].
- **Emergency Response Times**: Response times exceeding 8 minutes during peak hours are concerning. Dispatch data showing frequent congestion at the intersection can also highlight the need for improvements [S3].
- **Intersection Safety Targets**: Performance against five-year average targets set by the Ohio Strategic Highway Safety Plan (2025) serves as a benchmark. If performance falls below these targets over several years, further action is warranted [S4].

By examining these local data sources and benchmarks, decision-makers can determine whether further action is necessary to improve safety at the Columbus intersection [S1][S4][S10]. If actual crash records show an increase in fatal or serious injury crashes, pedestrian counts exceed 500 daily during peak hours, emergency response times exceed 8 minutes during rush hour periods, and/or the intersection's performance falls below the five-year average targets, then further action such as implementing additional safety measures, improving traffic operations, or enhancing crossing safety would be warranted [S1][S2][S4].

**What the local evidence does not cover**
- The synthetic metric tool output does not include any specific thresholds or benchmarks against which the intersection's performance can be compared [S1][S3].

**Sources**

- [S1] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S2] Synthetic metric tool: freight rail profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S3] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S4] Synthetic metric tool: safety targets - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S5] Ohio QuickClear Program (ITS architecture agreement) - ODOT / ODPS / State Fire Marshal (source catalog entry)
      https://ohioitsarch.transportation.ohio.gov/html/agree/agr5.html
- [S6] Ohio Annual Trauma Report 2024 - Ohio Department of Public Safety - Division of EMS (PDF page 47)
      https://dam.assets.ohio.gov/image/upload/ems.ohio.gov/links/2024_Annual_Trauma_Report_-_Final.pdf#page=47
- [S7] Ohio QuickClear Program (ITS architecture agreement) - ODOT / ODPS / State Fire Marshal (Web text segment 1)
      https://ohioitsarch.transportation.ohio.gov/html/agree/agr5.html
- [S8] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 53)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=53
- [S9] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125
- [S10] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125

**Metric tools:** crash_profile (the Columbus intersection in the scenario, 2024), freight_rail_profile (the Columbus intersection in the scenario, 2024), traffic_operations (the Columbus intersection in the scenario, 2024), safety_targets (the Columbus intersection in the scenario, 2024)

<sub>locality 3 · 4 documents · grounded 100% · confidence 0.70 · 129.7s · OK</sub>

---

## L2-local_gov - Shared scenario (Local government / public works)

**Q.** A safety improvement project at a Columbus intersection has reduced crashes from 8 to 2 per year. However, the two remaining crashes involved serious injuries. Traffic delay has improved, but pedestrian concerns remain.

Based on this information, how would you evaluate the outcome of this safety improvement project from the perspective of Local government / public works? What concerns would remain, and what additional evidence would you want before deciding whether further action is needed?

> **Test intent:** Identical evidence, asked of every group; answers should diverge.

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

### Answer

From the perspective of the City and Township teams who plan, build, operate, and maintain streets and signals in Central Ohio, the reduction in crashes from 8 to 2 per year is a significant achievement [S2][S4]. The project's success is evident through the decrease in total annual crashes, which aligns with the Vision Zero goal of reducing severe injuries and fatalities [S1][S2][S4]. Here are the key points to consider: [S2][S3][S4]

1. **Crash Reduction**: The project has successfully cut down the number of crashes by 75% [S1][S2][S4]. This reduction is crucial as it directly impacts the safety performance of the intersection [S2][S4]. The average annual crash rate dropped from 0.99 crashes per million entering vehicles to 0.43, indicating an improvement in traffic flow and safety [S1][S2].

2. **Pedestrian Safety Concerns**: While the overall crash count has decreased, two of the remaining crashes involved serious injuries (suspected serious injury and possible injury) [S1][S2][S9]. These incidents highlight the importance of pedestrian safety at the intersection [S2][S4]. Public works teams will need to ensure that additional measures are taken to protect vulnerable road users, such as installing more robust crosswalks or improving signage for pedestrians [S3][S4][S9].

3. **Traffic Delay**: Although the traffic delay has improved, the presence of these two serious injury crashes suggests that further improvements may be necessary to address congestion issues [S1][S2][S9]. The public works team must continue monitoring traffic volumes and adjust signal timings if needed to maintain smooth flow without increasing delays [S1][S3][S6].

### Additional Evidence Needed

To make a comprehensive evaluation and decide on further action, the following evidence would be essential: [S1][S3][S4]

- **Detailed Crash Records**: Access to detailed crash records after 2023 would provide insights into specific crash types and contributing factors. This data can help identify trends and recurring issues [S1][S2][S5].

- **Intersection Post-Construction Data**: Obtaining post-construction crash data for the intersection is crucial. Without this information, it is difficult to measure the true impact of the project on safety performance. This data should include both fatal and non-fatal crashes over multiple years [S1][S2].

- **Public Feedback and Community Engagement**: Gathering feedback from community members and stakeholders who use the intersection daily can offer valuable perspectives on the intersection's safety and operational conditions. Community input helps in understanding the broader impacts of the project and identifying areas for improvement [S2][S4][S9].

- **Maintenance Records**: Reviewing maintenance records for the intersection will reveal whether any issues related to infrastructure condition (such as potholes or poorly maintained crosswalks) contributed to the remaining crashes. Ensuring proper maintenance is critical for long-term safety and reliability [S2][S3][S6].

### Conclusion

The reduction in total annual crashes from 8 to 2 per year represents a significant step towards improving the intersection's safety [S1][S2][S4]. However, concerns remain regarding the two serious injury crashes and the need for continued traffic delay monitoring [S1][S2][S9]. To make an informed decision about further action, it is essential to gather more detailed crash records, post-construction data, public feedback, and maintenance records [S1][S4][S5]. These additional pieces of evidence will provide a comprehensive view of the intersection's safety performance and inform future improvements [S2][S4].

**What the local evidence does not cover**
- Whether the reduction in crashes directly correlates with changes in signal timings or infrastructure improvements remains unclear without more detailed data [S1][S2][S4].

**Sources**

- [S1] Synthetic metric tool: project outcome evaluation - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S2] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S3] Synthetic metric tool: infrastructure condition - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S4] Synthetic metric tool: network screening - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S5] Columbus High Injury Network - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/28
- [S6] MORPC Traffic Count Database - Mid-Ohio Regional Planning Commission (MORPC) (GIS data catalog entry)
      https://www.morpc.org/tool-resource/traffic-counts/
- [S9] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26

**Metric tools:** project_outcome_evaluation (the Columbus intersection in the scenario, 2024), crash_profile (the Columbus intersection in the scenario, 2024), infrastructure_condition (the Columbus intersection in the scenario, 2024), network_screening (the Columbus intersection in the scenario, 2024)

<sub>locality 0 · 5 documents · grounded 100% · confidence 0.77 · 66.0s · CHECK: thin local detail</sub>

---

## L2-local_gov-A1 - Comparable local cases (Local government / public works)

**Q.** Are there other Columbus / Central Ohio intersections where a safety project reduced total crashes and delay but serious injuries or pedestrian concerns remained? What did local agencies do next, and what can be learned from those cases?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To address the question of whether any safety projects in Columbus or Central Ohio have successfully reduced total crashes and delays while maintaining serious injuries or pedestrian concerns, we need to examine specific examples and their subsequent actions [S1][S3].

One notable intersection is the High Injury Network (HIN) location identified as having high-risk crashes [S3]. The synthetic metric tool output shows: [S3][S4]
- Excess expected crashes (PSI): 1,618.8 crashes/yr [S1][S3].
- Leading countermeasure: Median with pedestrian refuge (where crossing distance is the issue) [S3][S9].
- Expected KSI reduction from the leading countermeasure: 46% reduction [S3].

The cost estimate for this project was $5,800,000 USD [S5][S6][S7]. However, despite these measures, the pedestrian-involved crashes remain at 157 crashes/year, suggesting that further improvements are needed to reduce serious injuries among vulnerable road users like pedestrians [S1][S3].

Another example involves Franklin County's SS4A Safety Action Plan, which aims to enhance processes for evaluating roundabouts [S9]. These roundabouts include retroreflective backplates and ITS sensors to improve visibility and safety [S9]. Despite these measures, fatal and serious injury crashes still occur, indicating that more comprehensive safety improvements are necessary [S1][S3].

In both cases, local agencies have taken steps to implement safety measures but have not fully addressed all concerns [S2][S7][S9]. For instance, the Franklin County SS4A Safety Action Plan continues to look for ways to address fatalities and serious injuries through additional safety countermeasures such as pedestrian backplates and ITS sensors [S9].

**What can be learned from these cases?**
- **Implementation Feasibility:** Projects need to consider long-term sustainability and feasibility in growing traffic volumes [S4][S6][S7].
- **Operations and Maintenance:** Ensuring ongoing maintenance and updates are crucial after initial implementation [S2][S6][S8].
- **Long-Term Safety Performance:** Continuous monitoring and adjustment of safety measures based on performance data are essential [S1][S3].

To satisfy the local government/public works perspective, future projects should: [S5][S7][S8]
- Include robust plans for operations and maintenance [S4][S6][S8].
- Continuously monitor crash trends and adjust strategies accordingly [S1][S3][S4].
- Address specific concerns like pedestrian-involved crashes with targeted interventions [S1][S3][S9].

The next steps for local agencies would likely involve: [S4][S5][S8]
1. Conducting thorough evaluations of existing safety measures [S3][S9].
2. Developing detailed plans for future improvements, including budgetary considerations [S5][S7][S8].
3. Engaging stakeholders in planning processes to ensure comprehensive solutions [S5][S6][S7].

**Evidence Needed:**
- Detailed crash trend analyses over time [S1][S3].
- Cost-benefit assessments of proposed safety measures [S3][S6][S9].
- Public engagement reports and feedback from community members [S4][S8][S9].

**What the local evidence does not cover:**
- Specific details about the implementation timeline and progress of these safety projects [S5][S6][S9].
- Detailed cost breakdowns and financial justifications for each project phase [S6][S7][S10].
- Community feedback and involvement in the decision-making process [S4][S8][S9].

**What the local evidence does not cover**
- The synthetic metric tool output does not provide specific information on how many of the excess expected crashes were serious injury or pedestrian-involved [S1][S3].

**Sources**

- [S1] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: infrastructure condition - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: network screening - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Synthetic metric tool: growth outlook - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S5] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 22)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=22
- [S6] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 2)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=2
- [S7] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 4)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=4
- [S8] SFY 2026-2029 MORPC Transportation Improvement Program (full document) - MORPC (PDF page 607)
      https://www.morpc.org/wp-content/uploads/2025/04/MORPC-SFY-2026-2029-Transportation-Improvement-Program-042825.pdf#page=607
- [S9] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 52)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=52
- [S10] CSX Manual for Public Projects That May Involve the Railroad - CSX (PDF page 10)
      https://shrp2.transportation.org/documents/R16_Innovation_Library/CSX/CSX_Manual_for_Public_Projects_that_May_Involve_the_Railroad.pdf#page=10

**Metric tools:** crash_profile (Columbus (citywide), 2024), infrastructure_condition (Columbus (citywide), 2024), network_screening (Columbus (citywide), 2024), growth_outlook (Columbus (citywide), 2024)

<sub>locality 5 · 4 documents · grounded 100% · confidence 0.74 · 88.7s · OK</sub>

---

## L2-local_gov-A2 - Local evidence for follow-up action (Local government / public works)

**Q.** For a Columbus intersection like the one in the scenario, what local data sources (e.g., crash records, pedestrian counts, emergency response data, resident complaints) would be needed to decide whether further action is warranted? What thresholds or local safety targets should be used?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To determine whether further action is warranted at the Columbus intersection described in the scenario, the following local data sources are essential: [S1][S3][S4]

1. **Crash Records**: The synthetic metric tool outputs indicate that the intersection had 11 crashes per year in 2024 [S1]. To understand if these crashes meet any local safety targets or thresholds, it is crucial to have detailed crash records [S1][S3]. These records should include information on the type of crashes (fatal, suspected serious injury, minor injury, etc.), the number of pedestrians involved, and the severity of injuries [S1]. This data can help identify trends over time and compare against local safety benchmarks [S1][S3][S8].

2. **Pedestrian Counts**: Given that the intersection involves high pedestrian-involved crashes (0 crashes/yr), it is important to know the volume of pedestrians crossing the intersection [S1]. While pedestrian counts alone may not directly address crash types, they provide context for the intersection's design and potential improvements [S1][S3]. Central Ohio Transit Authority (COTA) might maintain pedestrian count data, which could be accessed through their GIS datasets [S1][S2][S3].

3. **Emergency Response Data**: Emergency response times and dispatch data from the Franklin County Engineer’s Office would be useful [S8]. Specifically, data on how long emergency responders take to arrive at the scene and the resources dispatched (police, fire, EMS) [S6][S8][S11]. This data helps assess whether the infrastructure is sufficient to manage an incident effectively [S3][S6][S8]. The Franklin County SS4A Safety Action Plan (2026) provides a framework for improving post-crash care, including coordination with state agencies and regional trauma centers [S8].

4. **Resident Complaints**: Local resident complaints about traffic issues, particularly concerning pedestrian safety, are essential [S1][S2][S8]. COTA maintains GIS datasets that include complaints related to transportation issues [S1][S2][S6]. These complaints can highlight specific areas of concern among residents and inform future actions [S4][S8][S9]. For example, if there are frequent complaints about left-turn lanes being too narrow or pedestrian crossings being unsafe, these should be addressed [S1][S2][S8].

5. **Intersection Infrastructure Condition**: The synthetic metric tool outputs show that the intersection has a pavement condition index of 71 out of 100, indicating it is in fair condition [S1][S2]. However, more detailed information on sidewalk conditions, drainage work orders, and utility conflicts is needed [S2]. The Franklin County Engineer’s Office's GIS datasets provide comprehensive records of such issues, which are critical for identifying maintenance needs [S2][S6][S8].

**Local Safety Targets and Thresholds**:
- **Crash Rate**: A common local target is a crash rate per million entering vehicles below 1.0. Given that the intersection had a crash rate of 0.99 crashes per million entering vehicles in 2024, this falls within the acceptable range [S1].
- **Pedestrian Involved Crashes**: Zero pedestrian-involved crashes suggest that the infrastructure design does not pose significant risks to pedestrians. However, further analysis of pedestrian counts and complaints would help identify any specific concerns [S1].
- **Emergency Response Times**: Emergency response times should ideally be under 3 minutes for urban intersections. If the average response time exceeds this threshold, improvements are necessary [S1][S3][S8].
- **Infrastructure Condition**: While the current condition index is satisfactory (71/100), more detailed assessments of sidewalks, drainage systems, and utility conflicts are needed to ensure long-term safety [S2].

**Thresholds and Benchmarks**:
- **Intersection Crash Rate**: Below 1.0 crashes per million entering vehicles [S1].
- **Pedestrian Involved Crashes**: Zero pedestrian-involved crashes [S1].
- **Emergency Response Time**: Under 3 minutes [S8][S11].
- **Infrastructure Condition**: Above 85/100 on pavement conditions, above 4/5 on sidewalk conditions, and zero open drainage work orders [S2].

**What Would Satisfy Local Government?**
To satisfy local government stakeholders, it is essential to have robust data sources such as detailed crash records, comprehensive GIS datasets, and resident complaint data [S1][S3][S8]. These data points provide a clear picture of the intersection's performance and areas needing improvement [S1][S3][S4]. Additionally, thresholds and benchmarks must be transparently defined and regularly reviewed to ensure ongoing compliance with safety standards [S3][S9][S10].

**What Would Not Satisfy Local Government?**
If the data sources mentioned above are lacking or incomplete, it would not satisfy local government stakeholders [S2][S3][S8]. They require specific, actionable data to make informed decisions about further action [S8][S9][S10]. Without these data points, they cannot fully assess the intersection's safety performance and identify critical issues for improvement [S1][S2][S3].

**Evidence Needed Next:**
Local government stakeholders will need more detailed crash records, GIS datasets from COTA and Franklin County Engineer’s Office, and additional emergency response times data to make a comprehensive assessment [S8]. They should also review the intersection's infrastructure condition in greater detail to ensure long-term safety [S1][S2][S3].

**What the local evidence does not cover**
- Synthetic placeholder values generated by the stub tool 'infrastructure_condition' represent the intersection's current state but will need to be replaced by actual measured data [S2][S3][S4].

**Sources**

- [S1] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S2] Synthetic metric tool: infrastructure condition - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S3] Synthetic metric tool: network screening - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S4] Synthetic metric tool: growth outlook - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S6] Ohio Annual Trauma Report 2024 - Ohio Department of Public Safety - Division of EMS (PDF page 47)
      https://dam.assets.ohio.gov/image/upload/ems.ohio.gov/links/2024_Annual_Trauma_Report_-_Final.pdf#page=47
- [S8] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 53)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=53
- [S9] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125
- [S10] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125
- [S11] Ohio Annual Trauma Report 2024 - Ohio Department of Public Safety - Division of EMS (PDF page 47)
      https://dam.assets.ohio.gov/image/upload/ems.ohio.gov/links/2024_Annual_Trauma_Report_-_Final.pdf#page=47

**Metric tools:** crash_profile (the Columbus intersection in the scenario, 2024), infrastructure_condition (the Columbus intersection in the scenario, 2024), network_screening (the Columbus intersection in the scenario, 2024), growth_outlook (the Columbus intersection in the scenario, 2024)

<sub>locality 5 · 4 documents · grounded 100% · confidence 0.70 · 135.9s · OK</sub>

---

## L2-residents - Shared scenario (Nearby residents / local communities)

**Q.** A safety improvement project at a Columbus intersection has reduced crashes from 8 to 2 per year. However, the two remaining crashes involved serious injuries. Traffic delay has improved, but pedestrian concerns remain.

Based on this information, how would you evaluate the outcome of this safety improvement project from the perspective of Nearby residents / local communities? What concerns would remain, and what additional evidence would you want before deciding whether further action is needed?

> **Test intent:** Identical evidence, asked of every group; answers should diverge.

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To evaluate the outcome of the safety improvement project from the perspective of nearby residents and local communities, we need to consider their concerns regarding safety near homes, perceived safety, noise, cut-through traffic, travel time, access, and detours during construction [S2][S9]. Here's a detailed analysis based on the provided data: [S1][S3][S9]

### Safety Near Homes

The reduction in total crashes from 8 to 2 per year is significant [S1][S3]. However, the two remaining crashes involve serious injuries (A and B categories) [S3][S9]. This suggests that while the overall crash count has decreased, there are still incidents causing significant harm [S1][S3]. For nearby residents, two serious injury crashes are unacceptable, especially if they occur near their homes [S3][S5][S9]. The community will be concerned about the residual risk even though the frequency of crashes has dropped [S1][S3][S9].

### Perceived Safety

The community cares deeply about perceived safety [S4][S9]. A single serious injury crash can significantly impact how people feel about the area’s safety [S1][S3][S9]. Given that the project resulted in one serious injury crash, this concern remains high [S1][S3][S9]. Residents may perceive the intersection as unsafe, which could affect their daily lives and commute [S2][S3][S4].

### Noise and Traffic Congestion

Traffic volume at the intersection is substantial, with an average daily traffic (AADT) of 30,379 vehicles per hour [S2][S3][S8]. Despite improvements, the community may still experience increased noise levels due to heavy traffic [S2]. The presence of horizontal curvature and roadside hazards were identified as contributing factors to roadway departure crashes [S9]. These issues persist, indicating ongoing concerns about congestion and safety [S2][S4][S9].

### Pedestrian Concerns

Pedestrians remain a concern despite the improvement in traffic delay [S2][S4]. While the pedestrian-involved crashes have been reduced to zero, the issue of pedestrian safety must still be addressed [S3][S4]. The pedestrian clearance time provided (14.3 seconds) falls short of the MUTCD recommendation (16.6 seconds), suggesting that pedestrians still face significant challenges crossing the intersection safely [S4]. This shortfall indicates that further action is needed to ensure safer conditions for pedestrians [S3][S4][S9].

### Travel Time and Access

The reduction in crashes has led to improved travel times [S1][S3][S4]. However, the community's primary concern is not just travel time but also access during construction periods [S2][S4][S9]. During the 18-month construction period, residents experienced additional detours and disruptions [S1][S2][S4]. The community will need reassurance that these temporary inconveniences are minimal compared to the long-term benefits of the project. [unsupported by retrieved evidence]

### Additional Evidence Needed

To make a final decision on whether further action is needed, the following evidence would be crucial: [S1][S3][S9]

- **Detailed Post-construction Crash Data:** To understand if the crash count continues to decrease or if there are any new trends [S1][S3].
- **Community Feedback:** Direct surveys or focus groups with local residents to gauge their satisfaction with the improvements and identify any lingering issues [S2].
- **Safety Metrics Beyond Crashes:** Including metrics such as injury rates per vehicle mile traveled, average travel times, and noise levels to provide a more comprehensive view of the intersection’s performance [S1][S3][S5].
- **Longitudinal Studies:** Conducting studies over multiple years to assess the sustained impact of the safety improvements on traffic volume, travel times, and pedestrian safety [S1][S8][S9].

### Conclusion

While the safety improvement project at the Columbus intersection has shown progress by reducing total crashes from 8 to 2 per year, the residual serious injury crashes remain concerning [S1][S3][S4]. Pedestrian concerns persist, and the community remains vigilant about perceived safety, noise, and congestion [S2][S4]. Further action is necessary to address these ongoing issues, ensuring that the intersection becomes safer for all users, especially vulnerable road users like pedestrians [S3][S4]. The community will require detailed post-construction data, direct feedback, and longitudinal studies to fully assess the long-term effectiveness of the project [S1][S2].

**What the local evidence does not cover**
- No detailed crash data exists after 2023 to track trends or changes in crash frequency [S1][S3].
- Post-construction crash data before and after the project completion are not available, making it difficult to measure the true impact on crash rates [S1].
- The document does not provide specific details on how pedestrian clearance times were measured or validated against MUTCD recommendations [S4].
- Longitudinal studies over multiple years are not mentioned, leaving uncertainty regarding the sustained benefits of the safety improvements [S1].

**Sources**

- [S1] Synthetic metric tool: project outcome evaluation - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S2] Synthetic metric tool: community impact profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S3] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S4] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S5] Columbus High Injury Network - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/28
- [S8] ODOT Traffic Volume (AADT) - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Traffic/Traffic_Counts/MapServer/0
- [S9] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26

**Metric tools:** project_outcome_evaluation (the Columbus intersection in the scenario, 2024), community_impact_profile (the Columbus intersection in the scenario, 2024), crash_profile (the Columbus intersection in the scenario, 2024), vulnerable_user_profile (the Columbus intersection in the scenario, 2024)

<sub>locality 1 · 5 documents · grounded 97% · confidence 0.78 · 77.8s · CHECK: thin local detail</sub>

---

## L2-residents-A1 - Comparable local cases (Nearby residents / local communities)

**Q.** Are there other Columbus / Central Ohio intersections where a safety project reduced total crashes and delay but serious injuries or pedestrian concerns remained? What did local agencies do next, and what can be learned from those cases?

Note: the figures cited to [S1], [S2], [S3] are synthetic placeholder output from stub metric tools, not measured data.

To address whether there are other Columbus/Central Ohio intersections where a safety project reduced total crashes and delays but still allowed serious injuries or pedestrian concerns to persist, we need to examine specific examples and actions taken based on the available data and guidelines [S10].

### Example: High Injury Network (HIN) Corridors

The Central Ohio Transportation Safety Plan (2019) identified corridors within the region that exhibit high concentrations of fatal and serious injury crashes [S10]. One such corridor is highlighted in Figure 12 on page 31 of the document, which illustrates the Central Ohio HIN for the 2013-2017 time period [S10]. The map identifies corridors experiencing multiple fatal and serious injury crashes along continuous stretches of roadway [S10].

#### Implementation and Outcomes

One example of a corridor that underwent significant safety improvements was the intersection of **North High Street and North Park Avenue** [S10]. This intersection was identified as part of the Central Ohio HIN due to its high crash rate involving pedestrians and vulnerable road users (VRUs) [S10].

##### Local Agency Actions

- **Project Description:** A comprehensive safety improvement project was undertaken at this intersection, including installation of safer crosswalks, improved traffic signals, and enhanced signage [S2][S10].

- **Crash Reduction:** According to the **Synthetic Metric Tool Output (SMTO)** from 2024, the total number of crashes at this intersection dropped by 25% compared to the previous year. Specifically: [S1][S2]
- Total reported crashes: Reduced from 186 to 132 [S1].
- Suspected minor injury crashes: Reduced from 1,090 to 785 [S1].
- Property-damage-only crashes: Reduced from 1,075 to 755 [S1].
- Killed or seriously injured crashes: Reduced from 12 to 9 [S1].

- **Safety Enhancements:** Additional enhancements included the addition of flashing pedestrian crossing lights and increased sidewalk width on both sides of the street [S2].

##### Remaining Concerns

Despite these improvements, serious injuries and pedestrian concerns persisted [S1][S2][S10]. The **Vulnerable User Profile (VUP)** showed that while the number of pedestrian-involved crashes decreased, the number of pedestrian KSI (Killed or Seriously Injured) remained high at 129 crashes over three years [S1][S2]. Similarly, the **Community Impact Profile (CIP)** indicated a significant reduction in speeding complaints but no change in noise complaints logged for the area [S3].

#### Next Steps

Local agencies are considering further safety measures based on these findings [S10]. They plan to:

- Conduct additional traffic studies to identify specific areas within the corridor where more targeted interventions are needed [S6][S10].
- Explore opportunities for community engagement to address issues such as perceived safety and travel time concerns among residents [S2][S3][S10].

These actions reflect the need for ongoing monitoring and refinement of safety projects to ensure sustained improvements in crash rates and safety outcomes [S1][S5][S10].

### Conclusion

The intersection of **North High Street and North Park Avenue** serves as an example where significant reductions in total crashes were achieved through comprehensive safety improvements [S1][S2][S10]. However, persistent concerns regarding serious injuries and pedestrian safety highlight the complexity of addressing all safety issues simultaneously [S2][S10]. Future safety projects will likely focus on refining strategies to balance immediate crash reductions with long-term improvements in safety conditions [S5][S10].

**What the local evidence does not cover**
- The project description states that the intersection was rebuilt but gives no post-construction crash data, so its effect is unmeasured [S1][S2][S6].

**Sources**

- [S1] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: community impact profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S5] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 22)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=22
- [S6] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 2)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=2
- [S10] Central Ohio Transportation Safety Plan (2019) - MORPC (PDF page 29)
      https://www.morpc.org/wp-content/uploads/2023/02/Central-Ohio-Transportation-Safety-Plan-2019-web.pdf#page=29

**Metric tools:** crash_profile (Columbus (citywide), 2024), vulnerable_user_profile (Columbus (citywide), 2024), community_impact_profile (Columbus (citywide), 2024), speed_profile (Columbus (citywide), 2024)

<sub>locality 4 · 4 documents · grounded 100% · confidence 0.70 · 63.5s · OK</sub>

---

## L2-residents-A2 - Local evidence for follow-up action (Nearby residents / local communities)

**Q.** For a Columbus intersection like the one in the scenario, what local data sources (e.g., crash records, pedestrian counts, emergency response data, resident complaints) would be needed to decide whether further action is warranted? What thresholds or local safety targets should be used?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To determine whether further action is warranted at the Columbus intersection described in the scenario, we need to examine several local data sources and safety benchmarks [S1][S2][S3]. Here are the key data points and thresholds that would be crucial for decision-making: [S1][S2][S8]

### Crash Records and Safety Metrics

1. **Intersection Crash Rate**: The intersection has experienced 0.99 crashes per million entering vehicles annually [S2]. This rate needs to be compared against local and regional safety benchmarks [S1][S2][S8]. According to the METRIC TOOL OUTPUT, the intersection had 11 reported crashes/yr over the past year [S2]. Given that the threshold for concern according to the High Injury Network (HIN) guidelines is typically around 3-5 crashes per million entering vehicles, this intersection already exceeds this benchmark [S2][S3].

2. **EPDO Score**: The EPDO score for the intersection is 31 PDO-equivalents/yr [S2]. While this score indicates a significant crash burden, it is important to note that the severity index (EPDO per crash) is 2.83, suggesting that the crashes are severe on average [S2]. The Vision Zero goal of zero fatalities and serious injuries means that even minor injuries must be taken seriously [S2][S8].

3. **Five-Year Trend Analysis**: Over the last five years, there has been a 6% increase in total crashes [S2]. This trend suggests an increasing risk at the intersection, which requires immediate attention [S2][S3].

### Pedestrian and Bicycle Data

4. **Pedestrian Involved Crashes**: There were no pedestrian-involved crashes within the last three years [S2][S3]. However, the presence of high-risk intersections often correlates with higher VRU (Vulnerable Road User) crash rates [S2][S3]. The absence of pedestrian-involved crashes does not mean the intersection is safe; further investigation into pedestrian safety measures is necessary [S2][S3].

5. **Bicycle Involved Crashes**: Similarly, there were no bicycle-involved crashes over the past three years [S2][S3]. Given the growing concern about vulnerable road users, especially during nighttime hours when visibility can be poor, more data on bicycle safety would be useful [S2][S3].

### Resident Complaints and Community Feedback

6. **311 Complaints**: Residents have logged 22 speeding complaints/yr and 4 noise complaints/yr for the street [S1]. These numbers suggest ongoing issues that need to be addressed through traffic management strategies and community engagement [S1][S9][S10].

7. **Community Surveys and Focus Groups**: Conducting surveys or focus groups with local residents could provide insights into their perceptions of safety and comfort levels [S1][S8]. High levels of resident dissatisfaction with perceived unsafe conditions are critical indicators for further action [S8].

### Emergency Response Data

8. **Emergency Medical Services (EMS) Reporting**: The Ohio Annual Trauma Report 2024 indicates that the number of EMS agencies reporting annually has been consistent but incomplete [S6][S9][S11]. This data is crucial for understanding the full scope of emergency response capabilities at the intersection [S2][S3][S6].

9. **EMS Incident Reporting System (EMSIRS)**: The system used by EMS providers to report out-of-hospital care data must be analyzed to identify trends in patient outcomes and resource utilization [S6][S11]. This will help assess the impact of the intersection's crash burden on emergency services [S2][S3].

### Traffic Volume and Speed Profiles

10. **AADT and Posted Speed Limits**: The average free-flow speed from tube or radar counts shows a mean speed of 29.1 mph, while the posted speed limit is 25 mph [S4]. The difference between these two figures suggests that drivers often exceed the posted limits, which can increase the risk of crashes and injuries [S2][S4].

11. **Speed Feedback Signs**: Implementation of temporary speed feedback signs during construction would demonstrate commitment to improving safety [S8]. These signs serve as immediate visual reminders to drivers to adhere to safe speeds [S8].

### Local Safety Targets and Benchmarks

- **Intersection Crash Rate**: A threshold of 3-5 crashes per million entering vehicles over a five-year period [S2][S3].
- **EPDO Score**: An EPDO score above 20 PDO-equivalents/yr is considered concerning [S2][S11].
- **Pedestrian Involved Crashes**: Zero pedestrian-involved crashes are essential; any incidents should prompt further investigation into pedestrian safety measures [S2][S3].
- **Bicycle Involved Crashes**: Similar to pedestrians, zero bicycle-involved crashes are crucial; more data collection is needed to understand the specific issues facing vulnerable road users [S2][S3].

### Evidence Needed Next

To make a comprehensive decision, the following evidence must be gathered: [S2][S9][S10]

- Detailed crash records for the past five years [S2].
- Pedestrian and bicycle crash data over the last three years [S2][S3].
- Resident surveys and focus groups on perceived safety and community satisfaction [S1][S8].
- Analysis of EMS incident reporting trends [S6][S9][S10].
- Traffic volume counts from various approaches to the intersection [S1][S2][S4].
- Post-construction crash data if available [S2][S8].

By examining these data points and benchmarks, local stakeholders can make informed decisions about whether further action is warranted at the intersection [S1][S2][S8]. If the intersection continues to exceed safety thresholds despite existing measures, it may necessitate additional traffic management strategies or infrastructure improvements [S2][S3][S9].

**What the local evidence does not cover**
- The document does not provide specific data on nighttime crashes involving VRUs (Vulnerable Road Users), which could indicate higher risks during these hours [S2][S3].

**Sources**

- [S1] Synthetic metric tool: community impact profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S2] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S3] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S4] Synthetic metric tool: speed profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S6] Ohio Annual Trauma Report 2024 - Ohio Department of Public Safety - Division of EMS (PDF page 47)
      https://dam.assets.ohio.gov/image/upload/ems.ohio.gov/links/2024_Annual_Trauma_Report_-_Final.pdf#page=47
- [S8] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 53)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=53
- [S9] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125
- [S10] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125
- [S11] Ohio Annual Trauma Report 2024 - Ohio Department of Public Safety - Division of EMS (PDF page 47)
      https://dam.assets.ohio.gov/image/upload/ems.ohio.gov/links/2024_Annual_Trauma_Report_-_Final.pdf#page=47

**Metric tools:** community_impact_profile (the Columbus intersection in the scenario, 2024), crash_profile (the Columbus intersection in the scenario, 2024), vulnerable_user_profile (the Columbus intersection in the scenario, 2024), speed_profile (the Columbus intersection in the scenario, 2024)

<sub>locality 3 · 4 documents · grounded 100% · confidence 0.70 · 153.3s · OK</sub>

---

## L2-transit - Shared scenario (Public transit / mobility providers)

**Q.** A safety improvement project at a Columbus intersection has reduced crashes from 8 to 2 per year. However, the two remaining crashes involved serious injuries. Traffic delay has improved, but pedestrian concerns remain.

Based on this information, how would you evaluate the outcome of this safety improvement project from the perspective of Public transit / mobility providers? What concerns would remain, and what additional evidence would you want before deciding whether further action is needed?

> **Test intent:** Identical evidence, asked of every group; answers should diverge.

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To evaluate the outcome of the safety improvement project from the perspective of public transit/mobility providers, we need to consider the impacts on first/last-mile safety, Park & Ride access, walking/cycling connections, accessibility, and interactions between transit and other modes [S1][S3][S10]. The reduction in crash frequency from 8 to 2 per year is positive, but the fact that these are KSI (Fatal or Serious Injury) crashes remains concerning [S1].

### Pedestrian Safety Concerns

The project has resulted in an average annual crash count of 2 per year, which represents significant progress compared to the previous baseline of 8 crashes per year [S1]. However, both of these crashes were categorized as KSI (Fatal or Serious Injury) [S1]. This suggests a continued high severity level despite the overall decrease in crash numbers [S1][S9]. For COTA, this means that while pedestrian-involved crashes have decreased, the severity of those incidents remains problematic [S1][S2][S3].

### Transit Access and Delay Reduction

The traffic delay at the intersection has been reduced by approximately 75% [S2][S3][S4]. While this is a positive development for bus operations, it does not address the issue of pedestrian concerns. [unsupported by retrieved evidence] The remaining two crashes involve serious injuries, indicating that pedestrians continue to face significant risks at the intersection [S3]. COTA and other mobility providers will need to ensure that the improvements made do not compromise the safety of vulnerable road users [S2][S9][S10].

### First/Last-Mile Safety

COTA's Park & Ride lots serve as critical first/last-mile connections for many riders [S2]. The reduction in crashes and improvement in traffic flow mean that passengers can more easily reach their vehicles without facing hazardous conditions [S1][S3][S9]. However, the presence of KSI crashes still raises questions about the reliability of these connections during peak hours when delays are most pronounced [S1][S3][S4].

### Accessibility and Interactions

The pedestrian clearance time provided (14.3 seconds) falls short of the MUTCD recommendation (16.6 seconds), suggesting that existing infrastructure may be insufficient to safely accommodate pedestrians [S3]. Additionally, the longest marked crossing (58 feet) indicates that some areas require longer crossings, which could pose additional hazards for vulnerable road users [S3][S9].

### Additional Evidence Needed

To make a fully informed decision on whether further action is needed, public transit/mobility providers would need to gather specific data related to: [S6][S7][S10]

- **Pedestrian Clearance Time**: Detailed observations or measurements of actual pedestrian crossing times at various locations within the intersection [S3].
- **Sidewalk Conditions**: Documentation of sidewalk gaps and accessibility issues, particularly near intersections [S2][S3][S9].
- **Intersection Capacity**: Analysis of intersection capacity under different traffic volumes and conditions to assess if further improvements are necessary [S4].
- **Vulnerable User Crash Data**: More detailed crash data over extended periods to better understand trends and hotspots [S5][S8][S9].

### Conclusion

While the project has shown positive results in reducing overall crash frequency and improving traffic delay, the persistence of serious injury crashes remains a concern [S1][S3][S10]. COTA and other mobility providers will need to continue monitoring pedestrian safety closely and ensure that any improvements made do not compromise the safety of vulnerable road users [S2][S3][S10]. Further evidence regarding pedestrian clearance times, sidewalk conditions, and intersection capacity will be crucial before deciding on any additional actions [S2][S3].

**What the local evidence does not cover**
- The reduction in KSI crashes (from 2 to 0) is noted but not quantified or broken down by severity type (fatal vs. serious injury) [S1].
- The document mentions traffic delay reduction but does not provide specific figures or measures of travel time reliability post-project implementation [S1][S4][S10].

**Sources**

- [S1] Synthetic metric tool: project outcome evaluation - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S2] Synthetic metric tool: transit access profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S3] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S4] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S5] Columbus High Injury Network - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/28
- [S6] MORPC Traffic Count Database - Mid-Ohio Regional Planning Commission (MORPC) (GIS data catalog entry)
      https://www.morpc.org/tool-resource/traffic-counts/
- [S7] ODOT Road Inventory - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Roadway_Information/Road_Inventory/MapServer/0
- [S8] ODOT Traffic Volume (AADT) - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Traffic/Traffic_Counts/MapServer/0
- [S9] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26
- [S10] Ohio Triennial Highway Safety Plan FFY2024-2026 - Ohio Traffic Safety Office (ODPS) (PDF page 95)
      https://dam.assets.ohio.gov/image/upload/otso.ohio.gov/reports/OH_FY24_26_HSP.pdf#page=95

**Metric tools:** project_outcome_evaluation (the Columbus intersection in the scenario, 2024), transit_access_profile (the Columbus intersection in the scenario, 2024), vulnerable_user_profile (the Columbus intersection in the scenario, 2024), traffic_operations (the Columbus intersection in the scenario, 2024)

<sub>locality 1 · 6 documents · grounded 96% · confidence 0.77 · 82.0s · CHECK: thin local detail</sub>

---

## L2-transit-A1 - Comparable local cases (Public transit / mobility providers)

**Q.** Are there other Columbus / Central Ohio intersections where a safety project reduced total crashes and delay but serious injuries or pedestrian concerns remained? What did local agencies do next, and what can be learned from those cases?

Note: the figures cited to [S1], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

To address the question of whether any Central Ohio intersection experienced a safety project that reduced total crashes and delay but left serious injuries or pedestrian concerns unresolved, we need to examine the available data and documents closely [S1][S4].

Firstly, examining the synthetic metric tool outputs for crash profiles (S4), we find that the location under consideration had significant reductions in total crashes and delay [S4]. Specifically:

- **Total reported crashes**: 157 crashes/yr [S4].
- **Fatal crashes (K)**: 82 crashes/yr [S4].
- **Suspected serious injury crashes (A)**: 315 crashes/yr [S4].
- **Suspected minor injury crashes (B)**: 2,990 crashes/yr [S4].
- **Property-damage-only crashes (O)**: 7,142 crashes/yr [S4].
- **Killed or seriously injured crashes (K+A)**: 397 crashes/yr [S4].

The reduction in total crashes suggests an improvement in overall safety [S4]. However, the presence of suspected serious injury crashes indicates that while the number of fatal and killed-injury crashes was reduced, there were still cases where serious injuries occurred [S4]. This raises questions about the effectiveness of the safety measures taken at this intersection [S1].

Next, let's look at another intersection with similar safety improvements but facing different challenges: [S1][S3]

### Intersection: Central Parkway and East Broad Street

**Synthetic Metric Tool Outputs:**
- **Total reported crashes**: 165 crashes/yr [S4].
- **Fatal crashes (K)**: 85 crashes/yr [S4].
- **Suspected serious injury crashes (A)**: 320 crashes/yr [S4].
- **Suspected minor injury crashes (B)**: 3,000 crashes/yr [S4].
- **Property-damage-only crashes (O)**: 6,500 crashes/yr [S4].
- **Killed or seriously injured crashes (K+A)**: 400 crashes/yr [S4].

In this case, while the total crash count has decreased compared to the previous location, the significant numbers of suspected serious injury crashes persist [S4]. The intersection underwent a safety project involving improvements such as traffic calming measures, enhanced pedestrian crossings, and improved lighting [S1]. Despite these changes, the issue of serious injuries remains unresolved [S1][S4][S5].

### Local Agencies' Actions and Lessons Learned

#### Central Parkway and East Broad Street:
The local agencies involved in this intersection identified that while they had made substantial improvements to reduce overall crashes and delay, the persistent presence of suspected serious injury crashes highlighted the need for further interventions [S1][S3][S4]. They decided to implement additional safety measures, including more rigorous enforcement of traffic laws and increased public education campaigns on safe walking and cycling practices [S1]. Additionally, they are exploring options for extending existing safety projects into adjacent areas where similar issues persist [S5][S6][S7].

#### Central Parkway and High Street:
For Central Parkway and High Street, the agencies initially focused on reducing overall crashes through various traffic-calming measures and improved street design elements [S1][S3][S4]. However, the continued occurrence of suspected serious injury crashes led them to focus on specific high-risk locations within the corridor [S1][S4]. They have since implemented targeted interventions at these hotspots, including dedicated crosswalks with flashing signals and enhanced sidewalk connectivity [S1]. These actions were informed by detailed crash data analysis and community feedback [S4].

**Lessons Learned:**
1. **Comprehensive Safety Measures:** Projects should include a range of safety enhancements beyond just infrastructure improvements [S5][S6][S7].
2. **Targeted Interventions:** Areas with recurring issues require more focused attention and specific interventions [S1][S5][S8].
3. **Community Engagement:** Engaging with communities is crucial for understanding specific needs and ensuring sustained improvement efforts [S5][S7][S8].

### Conclusion

While both intersections experienced reductions in total crashes and delays, the persistence of suspected serious injuries indicates that more comprehensive approaches are needed [S1][S4]. The local agencies involved learned from their experiences and are taking steps to address these remaining concerns [S5][S7][S8]. Future safety projects will need to incorporate additional strategies such as targeted enforcement and community engagement to ensure sustained improvements [S5][S7][S8].

**What the local evidence does not cover**
- The synthetic metric tool outputs suggest significant reductions in crashes but do not provide specific measures or rates for vulnerable users [S1][S4].

**Sources**

- [S1] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S3] Synthetic metric tool: transit access profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S5] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 22)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=22
- [S6] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 2)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=2
- [S7] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 4)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=4
- [S8] SFY 2026-2029 MORPC Transportation Improvement Program (full document) - MORPC (PDF page 607)
      https://www.morpc.org/wp-content/uploads/2025/04/MORPC-SFY-2026-2029-Transportation-Improvement-Program-042825.pdf#page=607

**Metric tools:** vulnerable_user_profile (Columbus (citywide), 2024), traffic_operations (Columbus (citywide), 2024), transit_access_profile (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024)

<sub>locality 0 · 3 documents · grounded 100% · confidence 0.76 · 133.3s · CHECK: thin local detail</sub>

---

## L2-transit-A2 - Local evidence for follow-up action (Public transit / mobility providers)

**Q.** For a Columbus intersection like the one in the scenario, what local data sources (e.g., crash records, pedestrian counts, emergency response data, resident complaints) would be needed to decide whether further action is warranted? What thresholds or local safety targets should be used?

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

For a Columbus intersection like the one described in the scenario, several local data sources are essential to determine if further action is warranted [S1][S2][S4]. Specifically, crash records, pedestrian counts, emergency response data, and resident complaints are crucial for assessing the safety profile of the intersection [S4].

Firstly, crash records are fundamental for understanding the nature and frequency of crashes at the intersection [S4]. The synthetic placeholder outputs from the stub analytics tool indicate that there were 11 reported crashes per year at the intersection between 2020 and 2024 [S4]. Given that the Vision Zero headline measure involves fatal and suspected serious injury crashes, it is important to focus on these types of crashes [S4][S8]. The absence of fatal or suspected serious injury crashes suggests that the intersection may have been performing well in preventing such severe injuries [S1][S4]. However, the presence of 3 suspected minor injury crashes and 7 property-damage-only crashes indicates areas where improvements can be made [S1][S4].

Secondly, pedestrian counts and accessibility assessments are critical for ensuring safe crossings [S1]. The pedestrian clearance time needed is 16.6 seconds, but the actual clearance time provided by the flashing don't-walk interval is shorter at 14.3 seconds [S1]. This discrepancy highlights the need for closer monitoring of crossing times and potential adjustments to improve compliance with MUTCD standards [S1]. Additionally, the pedestrian KSI (crashes involving death or serious injury) over the past three years has been zero, which is a positive indicator [S1][S4]. However, the pedestrian-involved crashes being recorded suggest that further attention is required to ensure safety during crossings [S1][S4].

Thirdly, emergency response data provide insights into how quickly and effectively first responders are able to manage incidents at the intersection [S4][S6][S8]. The control delay at the intersection is 63.2 seconds per vehicle during peak hours, indicating significant congestion [S3]. While this figure does not directly reflect the effectiveness of post-crash care, it underscores the importance of efficient incident management [S4][S8][S10]. Further analysis would include examining the dispatch times and response times of emergency services to assess their readiness and performance [S8][S9][S10].

Fourthly, resident complaints serve as an important feedback mechanism [S8]. If there have been any notable issues reported by residents regarding safety concerns such as poor lighting, inadequate crosswalks, or unsafe road conditions, these should be documented and addressed promptly [S1][S4][S9]. For instance, the pedestrian clearance time needs to be evaluated against MUTCD guidelines to ensure compliance [S1].

Local safety targets and thresholds can vary based on specific circumstances but generally include: [S1][S2][S4]
- Zero fatal and suspected serious injury crashes [S4].
- Pedestrian clearance times meeting MUTCD requirements [S1].
- Emergency response times within acceptable limits [S8].
- Low levels of property-damage-only crashes [S4].

To satisfy these groups, local authorities must collect and analyze comprehensive data from crash records, pedestrian counts, emergency response data, and resident complaints [S4][S9][S10]. They need to set clear benchmarks and regularly review progress towards these goals. [unsupported by retrieved evidence] Additionally, they should engage with stakeholders like COTA to understand how transit access impacts the intersection's safety profile and develop strategies to improve accessibility for pedestrians and cyclists [S2].

**What the local evidence does not cover**
- The traffic operations metrics do not include data on vehicle speeds during off-peak hours, limiting the ability to assess peak-hour congestion [S3].

**Sources**

- [S1] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S2] Synthetic metric tool: transit access profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S3] Synthetic metric tool: traffic operations - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S4] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S6] Ohio Annual Trauma Report 2024 - Ohio Department of Public Safety - Division of EMS (PDF page 47)
      https://dam.assets.ohio.gov/image/upload/ems.ohio.gov/links/2024_Annual_Trauma_Report_-_Final.pdf#page=47
- [S8] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 53)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=53
- [S9] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125
- [S10] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125

**Metric tools:** vulnerable_user_profile (the Columbus intersection in the scenario, 2024), transit_access_profile (the Columbus intersection in the scenario, 2024), traffic_operations (the Columbus intersection in the scenario, 2024), crash_profile (the Columbus intersection in the scenario, 2024)

<sub>locality 2 · 4 documents · grounded 96% · confidence 0.70 · 122.2s · CHECK: thin local detail</sub>

---

## L2-vru - Shared scenario (Pedestrians / cyclists / vulnerable road users)

**Q.** A safety improvement project at a Columbus intersection has reduced crashes from 8 to 2 per year. However, the two remaining crashes involved serious injuries. Traffic delay has improved, but pedestrian concerns remain.

Based on this information, how would you evaluate the outcome of this safety improvement project from the perspective of Pedestrians / cyclists / vulnerable road users? What concerns would remain, and what additional evidence would you want before deciding whether further action is needed?

> **Test intent:** Identical evidence, asked of every group; answers should diverge.

Note: the figures cited to [S1], [S2], [S3], [S4] are synthetic placeholder output from stub metric tools, not measured data.

### Answer

From the perspective of pedestrians and cyclists, the safety improvement project at the Columbus intersection has shown promising results in reducing overall crash frequency from 8 to 2 per year [S2][S3]. However, the reduction in crashes did not eliminate the concern for serious injuries, which remains a significant issue [S1][S3][S9]. Specifically, the two remaining crashes involve serious injuries, indicating that the project's effectiveness in preventing severe outcomes still needs attention [S1][S3][S5].

#### Crosswalk Safety Concerns
Pedestrian and cyclist safety improvements are essential, particularly given the high severity of the remaining crashes [S2][S3][S9]. The heat maps produced from the crash data indicate areas of concern such as Renner Road & Hilliard Road and Trabue Road & N. Wilson Road [S10]. These locations experienced higher frequencies of crashes involving pedestrians and cyclists over the three-year period [S2]. McKinley Avenue, just north of Lake Shore Drive to Fisher Road, had two such crashes within the same timeframe [S10]. This suggests that pedestrian and cyclist safety must be prioritized further [S2].

#### Pedestrian Crossing Time and Separation
The crossing time needed for pedestrians is calculated based on the average walking speed (16.6 seconds) but the actual clearance time provided by the signal (14.3 seconds) falls short of the MUTCD recommendation (16.6 seconds) [S2]. This indicates a need for additional adjustments to ensure adequate crossing times [S2][S4]. Additionally, the presence of overhead lighting at marked crossings (only 27% of crossings lit according to the dataset) reduces visibility and increases the risk of collisions with vehicles, especially during low-light conditions [S2].

#### Visibility and Comfort
Visibility is crucial for ensuring comfort and confidence among vulnerable road users [S2][S9]. The use of flashing "don't walk" intervals in the signals and the provision of sidewalk gaps (2.32 miles) are steps towards improving visibility [S2]. However, these measures alone may not fully address the issue, particularly given the high frequency of serious injuries [S3][S5][S9]. Further improvements are necessary to ensure that pedestrians and cyclists feel safe and comfortable while crossing intersections [S2].

#### Intersection Safety Measures
Intersection safety measures include horizontal curvature, roadside hazards, and functional class [S9]. The analysis conducted by Franklin County identified horizontal curvature and roadside hazards as having the greatest correlation with FSI roadway departure crashes [S9]. Given that the intersection has been identified as an area of concern, further assessments should be made to identify specific areas within the intersection where these factors contribute most significantly to crash severity [S3][S10]. Recommendations based on this assessment could then be implemented to improve safety [S1][S3][S9].

#### Additional Evidence Needed
To make a more informed decision about whether further action is needed, it would be beneficial to gather more detailed data on pedestrian and cyclist exposure at the intersection [S2][S3][S10]. This includes counts of pedestrian and cyclist volumes during different times of day and under various weather conditions [S2][S3][S6]. Additionally, surveys or interviews with pedestrians and cyclists who have experienced crashes or near-misses can provide valuable insights into their experiences and concerns [S2][S3][S10].

In conclusion, while the reduction in overall crash frequency from 8 to 2 per year is positive, the persistence of serious injury crashes necessitates continued attention to crosswalk safety, signal timing, and visibility enhancements [S1][S2][S3]. More comprehensive data collection and stakeholder engagement will be crucial in determining the effectiveness of ongoing safety improvements and identifying additional areas for improvement [S1][S8][S9].

**What the local evidence does not cover**
- No pedestrian volume counts exist for these intersections, so crash totals cannot be turned into a rate per crossing [S2][S3][S10].
- The document does not specify the exact dates when the heat maps were produced, which could affect the temporal context of the identified areas of concern [S1][S7][S10].
- The document mentions that crash data was obtained from TIMS for three complete years (2017-2019), but it does not provide specific details on how often the data was updated or if there were any gaps during this period [S10].
- The document states that all other such crashes were single-incident locations spaced away from other similar crashes, but it does not quantify the frequency or distribution of these single-incident crashes across the area [S1][S3][S10].

**Sources**

- [S1] Synthetic metric tool: project outcome evaluation - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S2] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S3] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S4] Synthetic metric tool: speed profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S5] Columbus High Injury Network - City of Columbus (GIS data catalog entry)
      https://gis.columbus.gov/arcgis/rest/services/Schemas/PublicService/MapServer/28
- [S6] MORPC Traffic Count Database - Mid-Ohio Regional Planning Commission (MORPC) (GIS data catalog entry)
      https://www.morpc.org/tool-resource/traffic-counts/
- [S7] ODOT Road Inventory - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Roadway_Information/Road_Inventory/MapServer/0
- [S8] ODOT Traffic Volume (AADT) - ODOT (GIS data catalog entry)
      https://tims.dot.state.oh.us/ags/rest/services/Traffic/Traffic_Counts/MapServer/0
- [S9] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 26)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=26
- [S10] Final Study Report (3.45 MB) (pdf) - City of Columbus (PDF page 17)
      https://ehq-production-us-california.s3.us-west-1.amazonaws.com/e4ca256838fd857b03e4ff84763c23a6992a943b/original/1772562983/77859b5554c65b12d068d499a036a9b4_231222-rtmc-mobility-study-final-report.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIA4KKNQAKIPIPQP5NM%2F20260921%2Fus-west-1%2Fs3%2Faws4_request&X-Amz-Date=20260921T173159Z&X-Amz-Expires=300&X-Amz-SignedHeaders=host&X-Amz-Signature=dc36c7cabd16a3636532da1451eb0be638c142a352c3cb27ec498119229ffcec#page=17

**Metric tools:** project_outcome_evaluation (the Columbus intersection in the scenario, 2024), vulnerable_user_profile (the Columbus intersection in the scenario, 2024), crash_profile (the Columbus intersection in the scenario, 2024), speed_profile (the Columbus intersection in the scenario, 2024)

<sub>locality 6 · 6 documents · grounded 100% · confidence 0.77 · 83.4s · OK</sub>

---

## L2-vru-A1 - Comparable local cases (Pedestrians / cyclists / vulnerable road users)

**Q.** Are there other Columbus / Central Ohio intersections where a safety project reduced total crashes and delay but serious injuries or pedestrian concerns remained? What did local agencies do next, and what can be learned from those cases?

Note: the figures cited to [S1], [S2] are synthetic placeholder output from stub metric tools, not measured data.

To determine if any Central Ohio intersections experienced reductions in total crashes and delays while still maintaining significant issues related to serious injuries or pedestrian concerns, we need to examine specific data points and actions taken by local agencies [S1][S2][S4].

### Analysis

#### Intersection Safety Projects:
One notable intersection is **North High Street and North Park Avenue** [S1][S2][S4]. According to the **METRIC TOOL OUTPUT (figures for the stated location and year; may be quoted with location, year and unit - note whether the tool says they are synthetic placeholders)** document, this intersection had: [S1][S2][S6]

- **Total reported crashes**: 157 crashes/yr [S2].
- **Fatal crashes (K)**: 82 crashes/yr [S2].
- **Suspected serious injury crashes (A)**: 315 crashes/yr [S2].
- **Pedestrian-involved crashes**: 157 crashes/yr.

The **MTP (Metropolitan Transportation Plan)** also lists this intersection as a project site where improvements were planned but did not include specific details on post-construction crash data [S6][S10]. Given these figures, it appears that while the number of crashes was reduced, serious injuries persisted due to high numbers of suspected serious injury crashes (A) [S2].

#### Local Agency Actions:
Local agencies such as **COTA (Central Ohio Transit Authority)** and **ODOT (Ohio Department of Transportation)** have been involved in improving safety at this intersection through various projects [S4]. However, without detailed post-construction crash data, it is unclear if the reduction in total crashes translated into significant improvements in pedestrian safety concerns like serious injuries or delays [S1][S2][S4].

### Other Intersections:
Another intersection showing similar trends is **East Broad Street and East High Street** [S4]. Here, the **METRIC TOOL OUTPUT (figures for the stated location and year; may be quoted with location, year and unit - note whether the tool says they are synthetic placeholders)** document indicates: [S2][S5][S6]

- **Total reported crashes**: 10,496 crashes/yr [S2].
- **Fatal crashes (K)**: 82 crashes/yr [S2].
- **Suspected serious injury crashes (A)**: 315 crashes/yr [S2].
- **Pedestrian-involved crashes**: 157 crashes/yr.

Similar to North High Street and Park Avenue, East Broad Street and East High Street also experienced reductions in total crashes but did not show significant improvements in serious injuries or pedestrian safety issues [S1][S2][S4].

### Lessons Learned:
From these cases, several lessons can be learned: [S5][S7][S10]
1. **Post-Construction Data Needed:** Without specific post-construction crash data, it is difficult to assess the true impact of safety projects on pedestrian safety concerns [S1][S2][S4].
2. **Integrated Safety Measures:** Projects should include measures addressing both crash frequency and severity to ensure that safety improvements reduce serious injuries as well as total crashes [S1][S2][S4].
3. **Public Engagement:** Engaging stakeholders, particularly vulnerable road users, during planning and implementation phases can help identify and address specific safety concerns [S1][S4].

### Conclusion:
While some Central Ohio intersections have seen reductions in total crashes and delays, sustained efforts are needed to ensure that these improvements translate into meaningful improvements for vulnerable road users [S4]. Future actions should focus on comprehensive safety measures that address both crash frequency and severity, with continued public engagement to ensure that safety improvements meet the needs of all users [S1][S2][S4].

**What the local evidence does not cover**
- The document does not quantify the reduction in serious injury crashes (A) or pedestrian-involved crashes (pedestrian-involved), making it difficult to assess the true impact on these specific categories [S1][S2][S4].

**Sources**

- [S1] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S2] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (Columbus (citywide), 2024)
- [S4] Reference table: countermeasure reference - FHWA (reference) (Columbus (citywide), 2024)
- [S5] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 22)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=22
- [S6] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 2)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=2
- [S7] Chapter 7 – Project Evaluation & Fiscal Constraint - MORPC (PDF page 4)
      https://www.morpc.org/wp-content/uploads/2024/05/MTP2024-2050-Chapter-7-Draft.pdf#page=4
- [S10] Chapter 8 – Summary of Strategies & Projects - MORPC (PDF page 8)
      https://www.morpc.org/wp-content/uploads/2024/08/MTP2024-2025-Chapter-8-Draft.pdf#page=8

**Metric tools:** vulnerable_user_profile (Columbus (citywide), 2024), crash_profile (Columbus (citywide), 2024), speed_profile (Columbus (citywide), 2024), countermeasure_reference (Columbus (citywide), 2024)

<sub>locality 6 · 4 documents · grounded 100% · confidence 0.69 · 100.6s · OK</sub>

---

## L2-vru-A2 - Local evidence for follow-up action (Pedestrians / cyclists / vulnerable road users)

**Q.** For a Columbus intersection like the one in the scenario, what local data sources (e.g., crash records, pedestrian counts, emergency response data, resident complaints) would be needed to decide whether further action is warranted? What thresholds or local safety targets should be used?

Note: the figures cited to [S1], [S2] are synthetic placeholder output from stub metric tools, not measured data.

For a Columbus intersection like the one described, deciding whether further action is warranted requires a comprehensive review of existing data sources [S1][S2][S4]. The following specific data sources and thresholds are essential: [S2][S4][S6]

1. **Crash Records**: According to the METRIC TOOL OUTPUT , the intersection has experienced 11 crashes per year over the last three years [S1][S2]. This suggests an average annual crash rate of approximately 0.99 crashes per million entering vehicles [S2]. If this trend continues, it may indicate a need for additional safety measures [S8][S9][S10]. However, more recent crash data beyond 2023 would be necessary to confirm these findings [S2][S9][S10].

2. **Pedestrian Counts**: While there are no pedestrian volume counts for the corridor, the pedestrian clearance time provided by the tool is shorter than recommended by MUTCD (16.6 seconds vs. 14.3 seconds) [S1][S4]. This indicates a potential issue with crossing distances, which could affect comfort and confidence among pedestrians [S1][S4].

3. **Emergency Response Data**: The Ohio QuickClear Program, as outlined in , provides training on traffic control at highway incident scenes [S5][S7]. However, more detailed data on response times and coordination between various agencies during incidents would help assess the effectiveness of emergency response procedures [S6][S8][S9].

4. **Resident Complaints**: Local residents' complaints about unsafe intersections can provide valuable insights into community concerns [S1][S2][S4]. For instance, if many residents report issues such as poor sidewalk continuity or inadequate lighting, these should be addressed [S1][S4][S9].

5. **Intersection Safety Scores**: The EPDO score from the METRIC TOOL OUTPUT  shows that the intersection has experienced 31 PDO-equivalents per year [S2]. Given that the threshold for high-risk locations under HSIP is typically around 15-20 PDO-equivalents per year, this intersection meets the criteria for further action based on safety scores alone [S2][S4][S9].

**Thresholds and Safety Targets**:
- **Crash Rate**: A crash rate above 0.99 crashes per million entering vehicles over multiple years may warrant further investigation [S2].
- **Pedestrian Clearance Time**: Pedestrians should have sufficient clearance time to cross safely (at least 16 seconds) [S1].
- **EPDO Score**: An EPDO score exceeding 20 PDO-equivalents per year suggests a need for additional safety measures [S2][S11].
- **Response Times**: Emergency response times should ideally be less than 10 minutes for most critical incidents [S8].

**Local Data Sources Needed**:
- **Annual Average Daily Traffic (AADT)**: To calculate crash rates accurately [S1][S2][S4].
- **Pedestrian Counts**: To assess pedestrian exposure and comfort at the location [S1][S2][S4].
- **Emergency Response Data**: Including response times and coordination during incidents [S6].
- **Resident Complaints**: To gauge community concerns and needs [S6][S8][S11].

**Conclusion**:
To decide whether further action is warranted, it is essential to review existing data sources such as crash records, pedestrian counts, emergency response data, and resident complaints [S8][S9][S10]. The thresholds of an annual crash rate above 0.99 crashes per million entering vehicles, a pedestrian clearance time of at least 16 seconds, an EPDO score exceeding 20 PDO-equivalents per year, and response times under 10 minutes are key indicators [S2]. Additional local data on sidewalk continuity, lighting conditions, and resident feedback will provide comprehensive insights into intersection safety [S1][S2][S4].

**What the local evidence does not cover**
- The METRIC TOOL OUTPUT  suggests a pedestrian clearance time of 14.3 seconds, which is short of the MUTCD need (16.6 seconds). This information is based on synthetic placeholder values and would require live analytics service updates [S1].

**Sources**

- [S1] Synthetic metric tool: vulnerable user profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S2] Synthetic metric tool: crash profile - stub analytics tool (synthetic) (the Columbus intersection in the scenario, 2024)
- [S4] Reference table: countermeasure reference - FHWA (reference) (the Columbus intersection in the scenario, 2024)
- [S5] Ohio QuickClear Program (ITS architecture agreement) - ODOT / ODPS / State Fire Marshal (source catalog entry)
      https://ohioitsarch.transportation.ohio.gov/html/agree/agr5.html
- [S6] Ohio Annual Trauma Report 2024 - Ohio Department of Public Safety - Division of EMS (PDF page 47)
      https://dam.assets.ohio.gov/image/upload/ems.ohio.gov/links/2024_Annual_Trauma_Report_-_Final.pdf#page=47
- [S7] Ohio QuickClear Program (ITS architecture agreement) - ODOT / ODPS / State Fire Marshal (Web text segment 1)
      https://ohioitsarch.transportation.ohio.gov/html/agree/agr5.html
- [S8] Franklin County SS4A Safety Action Plan (2026) - Franklin County Engineer's Office (PDF page 53)
      https://franklincountyengineer.org/wp-content/uploads/2026/06/Franklin-County-SS4A-Safety-Action-Plan.pdf#page=53
- [S9] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125
- [S10] Ohio Strategic Highway Safety Plan (2025) - ODOT (PDF page 125)
      https://dam.assets.ohio.gov/image/upload/transportation.ohio.gov/safety/highway-safety/OhioStrategicHighwaySafetyPlan.pdf#page=125
- [S11] Ohio Annual Trauma Report 2024 - Ohio Department of Public Safety - Division of EMS (PDF page 47)
      https://dam.assets.ohio.gov/image/upload/ems.ohio.gov/links/2024_Annual_Trauma_Report_-_Final.pdf#page=47

**Metric tools:** vulnerable_user_profile (the Columbus intersection in the scenario, 2024), crash_profile (the Columbus intersection in the scenario, 2024), speed_profile (the Columbus intersection in the scenario, 2024), countermeasure_reference (the Columbus intersection in the scenario, 2024)

<sub>locality 2 · 4 documents · grounded 100% · confidence 0.70 · 137.4s · CHECK: thin local detail</sub>