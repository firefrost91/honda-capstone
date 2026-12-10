# Local RAG vs frontier model, same ten questions

RAG: mlx-community/Qwen2.5-3B-Instruct-4bit with the Central Ohio corpus. Frontier: Claude Fable 5.1 (claude-fable-5-1), no tools, no retrieval.

| metric | local RAG | frontier (memory) |
|---|---|---|
| local terms per answer | 7.5 | 5.2 |
| specific local terms (corridors, plans, projects) | 1.7 | 0.0 |
| verified citations per answer | 10.6 | 0.0 |
| distinct local documents per answer | 8.5 | 0 |
| numeric figures per answer | 1.3 | 1.4 |
| share of figures found in the corpus | 1.0 | 1.0 |
| answers naming their limits | 1.0 | 0.9 |
| words | 381.4 | 178.3 |
| groundedness (RAG verification) | 1.0 | not checkable |

## Q1. What transportation safety issues are currently receiving attention in Columbus and Central Ohio?

**RAG** locality 12 · specific 2 (COTSP, Central Ohio Transportation Safety Plan) · citations 13 · figures 1/1 attested

The transportation safety issues currently receiving attention in Columbus and Central Ohio are primarily focused on high-risk intersections and segments, as well as specific corridors and infrastructure improvements [S1][S2][S11].
The Mid-Ohio Regional Planning Commission (MORPC) is working to address these issues through various plans and initiatives [S1][S2][S7].

One of the key areas of focus is the implementation of countermeasures at priority locations identified by ODOT's Highway Safety Improvement Program (HSIP) [S9][S10].
For instance, MORPC has integrated Vision Zero principles into its Metropolitan Transportation Plan and continues to host annual regional safety forums [S1][S2][S7].
These forums serve as platforms for advocating for public policies supporting Vision Zero principles and emphasizing safety improvements in federal transportation funding criteria [S4][S6][S8].

Additionally, MORPC collaborates with local agencies such as COTA and the City of Columbus on projects like the Safe Routes to School Program [S1][S2].
This program aims to improve pedestrian safety throughout the city by advancing $4 million in pedestrian improvements [S2][S11][S13].
Furthermore, the city continues to build Complete Street Infrastructure, which includes proven measures to decrease speeds and separate vulnerable road users, such as those found along transit routes and school zones [S11][S13].

Specifically, the High Injury Network (HIN) corridors that exhibit dangerous street characteristics—wide, multi-lane streets—are prioritized for targeted safety improvements [S8][S9][S11].
For example, HIN corridor 283, located between East Broad Street and East Third Street, is a focal point for safety efforts [S8][S11][S12].
The city also focuses on enhancing connectivity of traffic signals and cameras to further improve safety, particularly in high-risk areas [S2][S11].

Furthermore, the Central Ohio Transportation Safety Plan (COTSP), developed by MORPC, serves as a comprehensive safety plan that identifies critical safety priorities and sets benchmarks for improvement [S1].
The plan addresses various aspects of transportation safety, including transit safety, bicycle and pedestrian counts, and crash data analysis [S11].
MORPC regularly evaluates pedestrian- and bicyclist-involved crashes and identifies priority safety locations for further study, helping to identify areas needing physical safety improvements [S2][S5].

In summary, the transportation safety issues currently receiving attention in Columbus and Central Ohio include high-risk intersections and segments identified through ODOT's HSIP, specific corridors like HIN corridor 283, and infrastructure improvements such as Complete Street Infrastructure and enhanced traffic signal connectivity [S2][S9][S11].
These efforts are coordinated through plans and initiatives led by local agencies and organizations, with a focus on implementing countermeasures at priority locations to reduce serious injuries and fatalities [S2][S11].

**What the local evidence does not cover**
- Specific educational initiatives and their impacts on regional safety emphasis areas are not quantified or tracked here [S2][S3][S11].

**Frontier** locality 15 · specific 0 () · citations 0 · figures 2/2 attested

Columbus and Central Ohio are focused on several transportation safety issues. The City of Columbus adopted a Vision Zero program with the goal of eliminating traffic deaths and serious injuries, and it maintains a High Injury Network identifying the corridors where most severe crashes occur, typically wide arterials such as Cleveland Avenue, Morse Road, Broad Street, Livingston Avenue and Parsons Avenue. Pedestrian fatalities have been a persistent concern; Columbus has recorded dozens of pedestrian deaths per year, and the city has responded with crossing improvements, lighting and speed management. Speeding is a major focus, with lower speed limits in some neighborhoods and discussions about automated enforcement. The Mid-Ohio Regional Planning Commission (MORPC) sets regional safety performance targets for fatalities and serious injuries as required by federal rules and runs a regional safety program. The Ohio Department of Transportation (ODOT) has been rebuilding the I-70/I-71 interchange downtown, which has long been one of the state's highest-crash locations. Other themes include distracted driving, impaired driving, bicycle safety as the city expands its bikeway network, and safety around transit as COTA pursues the LinkUS bus rapid transit corridors. I do not have access to the latest annual report figures, so specific counts and years should be checked against Vision Zero Columbus and MORPC publications.

## Q2. Are there examples in Columbus where past transportation infrastructure decisions had long-term impacts on local communities? What can we learn from them?

**RAG** locality 5 · specific 1 (Spindler) · citations 12 · figures 2/2 attested

The context provided does not explicitly detail specific examples of long-term impacts from past transportation infrastructure decisions in Central Ohio [S4][S9][S12].
However, we can infer some relevant information based on the documents and their focus on safety, equity, and community engagement [S5][S9][S10].

One notable example is the RTMC Mobility Study (Section 16), which evaluates corridor conditions and future conditions for the Spindler to Tanglewood route [S4][S8].
The study highlights challenges such as diverse topography, limited right-of-way, railroad crossings, and multiple bridges [S8][S9][S10].
Despite these constraints, the document suggests that future improvements will require additional feasibility analysis and potential alterations to existing concepts [S8].
This indicates a recognition of the need for adaptive planning due to the complex nature of the corridor [S6][S8][S10].

Another relevant example is the Vision Zero Columbus Action Plan (pages 4-5) [S2][S3][S11].
The plan outlines strategies aimed at reducing traffic fatalities and serious injuries through various means, including increasing pedestrian and cyclist infrastructure [S10][S11].
For instance, BP 7: Ensure neighborhoods and activity centers have safe and comfortable connections for walking and bicycling to transit networks [S10].
This strategy underscores the importance of ensuring equitable access to safe transportation options across the city [S6][S7][S10].

Furthermore, the MTP 2024-2050 Appendix: Environmental Justice Technical Analysis (page 34) mentions the Central Ohio area's transportation expansion investments, indicating significant funding for both maintenance and major projects [S12].
While this does not directly address long-term impacts, it reflects the substantial investment in infrastructure over time [S1][S9][S12].

From these examples, we can learn that past decisions have had lasting implications on communities, particularly regarding safety and accessibility [S1][S8][S9].
The context emphasizes the need for community engagement and equity in transportation planning, suggesting that future infrastructure decisions should prioritize sustainable development and equitable access [S6][S7].
Additionally, recognizing the complexity of corridors like the Spindler to Tanglewood route highlights the necessity of adaptive planning to accommodate diverse challenges [S8][S10].

**What the local evidence does not cover**
- No specific examples of long-term impacts from past transportation infrastructure decisions are provided [S4][S6][S12].
- There are no documented studies or analyses focusing solely on the long-term effects of past decisions on particular communities [S1][S9][S12].
- Future plans do not explicitly outline strategies to mitigate negative impacts from previous infrastructure choices [S9][S10][S12].

**Frontier** locality 4 · specific 0 () · citations 0 · figures 3/3 attested

Yes. The clearest example is the construction of Interstates 70 and 71 through the near east side in the 1960s, which cut through the King-Lincoln Bronzeville neighborhood, a historically Black commercial and cultural district centered on Long Street and Mt. Vernon Avenue. The highway displaced residents and businesses and severed the neighborhood from downtown; decades later the Long Street Bridge was rebuilt with a cultural wall and a cap intended to reconnect the area, and the ongoing I-70/I-71 reconstruction includes similar reconnection elements. The lessons are that highway routing decisions have effects lasting generations, that the costs fell disproportionately on lower-income and minority neighborhoods, and that later reconnection is expensive and only partially repairs the damage. Similar dynamics occurred with I-670 and Hanford Village, and with urban renewal around the Market-Mohican area. For current planning the implication is to evaluate projects for community severance and environmental justice impacts up front, and to involve affected residents early. I am recalling this from general knowledge rather than from specific Columbus planning documents.

## Q3. Based on available local evidence, what information is still missing before recommending a safety improvement for a specific area in Columbus?

**RAG** locality 5 · specific 3 (McKinley Avenue, Renner Road, Trabue Road) · citations 7 · figures 0/0 attested

Based on the available local evidence, several critical pieces of information are still missing before recommending a safety improvement for specific areas in Columbus [S7][S12][S13].
Specifically:

- **Intersection Safety Data**: The source document mentions concerns at intersections such as Renner Road & Hilliard and Trabue Road & N. Wilson Road due to crash frequency and severity. However, there is no detailed intersection-specific data or analysis that would help prioritize these locations further. Without this intersection-level data, it is difficult to target improvements effectively [S4][S11].

- **Pedestrian and Cyclist Crash Patterns**: While the study identified areas of concern based on crash frequency and severity, including McKinley Avenue from just north of Lake Shore Drive to Fisher Road, there is no specific mention of pedestrian and cyclist crash patterns within these areas. Understanding where these crashes occur more frequently can guide targeted interventions [S11].

- **Public Engagement Feedback**: Although public engagement was conducted through an open house meeting, the responses were not systematically analyzed or documented. This means that while feedback was collected, its implications for future conditions assessment have not been fully explored. Comprehensive analysis of the public comments could provide valuable insights into community needs and priorities [S12].

**What the local evidence does not cover**
- No pedestrian volume counts exist for these corridors, so crash totals cannot be turned into a rate per crossing [S2][S9][S11].
- There is no specific mention of intersection safety data or intersection-level crash patterns at Renner Road & Hilliard and Trabue Road & N. Wilson Road [S11].
- Public engagement responses generated during the open house meeting are not systematically analyzed, leaving room for further detailed interpretation of community feedback [S12].

**Frontier** locality 2 · specific 0 () · citations 0 · figures 0/0 attested

Before recommending a safety improvement for a specific Columbus location, a planner would typically need several kinds of information that are often missing. First, detailed crash records for the location over several years, with severity, collision type, time of day and lighting conditions, so the countermeasure matches the crash pattern. Second, exposure data such as traffic volumes, pedestrian and bicycle counts, and speed studies, since crash counts alone cannot be turned into rates or compared across sites. Third, roadway inventory details such as lane configuration, signal timing, crossing distances, sight lines and lighting. Fourth, community input about near-misses and perceived safety, which crash data alone does not capture. Fifth, information about planned development and traffic growth that could change conditions, and about utility, right-of-way and drainage constraints that affect feasibility. Finally, cost estimates and the expected crash reduction from candidate countermeasures, usually from FHWA crash modification factors. Columbus and MORPC hold much of this data, but pedestrian counts, speed data and post-construction evaluations are commonly the thinnest. I cannot say which specific data sets exist for a given intersection without access to local records.

## Q4. Are there past transportation projects in Columbus that took longer or cost more than originally expected? What can we learn from these cases about local factors that should be considered in future projects?

**RAG** locality 3 · specific 0 () · citations 9 · figures 0/0 attested

To determine if there are past transportation projects in Columbus that took longer or cost more than originally expected, we need to examine specific examples from the provided documents [S9][S10][S12].
The MTP 2024-2050 Appendix: Environmental Justice Technical Analysis (S10) mentions a technical analysis for environmental justice impacts but does not provide direct evidence of overruns or delays [S11].

However, S8 provides an example of projected improvements and evaluation for the intersection study [S9].
While it does not explicitly mention costs or timelines, it describes conceptual plans for various improvements including widened freeways, lane management additions, and modified intersections [S9][S10].
These improvements suggest significant investments in infrastructure, which could potentially lead to cost overruns or schedule delays due to unforeseen complexities during implementation [S1][S10][S12].

Additionally, S9 details the RTMC Mobility Study, which outlines proposed improvements at intersections [S9].
The source document notes that while some improvements were recommended, others were dismissed due to physical constraints [S9].
This suggests that future projects may face similar challenges related to feasibility and budgeting constraints [S1][S5][S10].

Furthermore, S10 lists several projects with estimated costs and time periods [S5][S10][S12].
For instance, the "Unmapped/Grouped Projects" section includes items such as widening freeways, adding lanes, and modifying intersections [S9][S10][S12].
However, these sections do not include detailed information on actual project outcomes or cost overruns [S5][S9][S12].

Given these observations, we can infer that local factors such as physical constraints, unexpected engineering issues, and changes in community support or land use plans could significantly impact the timeline and budget of transportation projects [S1][S2][S6].
Future projects should therefore be carefully scoped and monitored to account for potential delays and increased costs [S1][S5][S10].

**What the local evidence does not cover**
- No specific examples of past projects that took longer or cost more than originally expected are provided [S1][S5][S10].
- Detailed data on actual project outcomes and cost overruns is lacking from the documents [S1][S5][S9].
- Information on how specific local conditions influenced project timelines and budgets is not documented [S1][S5][S8].

**Frontier** locality 10 · specific 0 () · citations 0 · figures 5/5 attested

Several Columbus-area projects have run longer or cost more than planned. The I-70/I-71 downtown split reconstruction has been underway in phases since the early 2010s, with total cost estimates rising well past the original figures and the schedule extended into the 2030s because of its complexity, phasing around traffic, and funding availability. The I-270/US-23 interchange and the US-33/I-270 work in Dublin also saw cost growth. The Columbus Crossroads project and the Scioto Peninsula greenway work had scope and budget changes. Common local factors include aging utilities under downtown streets, the need to maintain traffic on heavily used freeways during construction, soil and groundwater conditions near the Scioto and Olentangy rivers, coordination among ODOT, the city and MORPC, and inflation in construction costs, which was severe after 2021. The lessons are to carry realistic contingencies, to phase large projects, and to resolve utilities and right-of-way early. I am not able to quote the original and final cost figures reliably from memory, so these should be verified with ODOT project pages.

## Q5. If Columbus wants to reduce serious crashes, what types of transportation improvements should it prioritize based on local evidence?

**RAG** locality 11 · specific 5 (COTSP, Central Ohio Transportation Safety Plan, McKinley Avenue, Renner Road, Trabue Road) · citations 11 · figures 0/0 attested

If Columbus wants to reduce serious crashes, it should prioritize transportation improvements based on the existing evidence and plans [S3][S5][S7].
The High Injury Network (HIN) map, identified by the Central Ohio Transportation Safety Plan (COTSP), highlights corridors with concentrated severe crashes [S9].
Specifically, the HIN includes high-risk intersections such as Renner Road & Hilliard Road and Trabue Road & N [S9][S10][S12].
Wilson Road.
Additionally, McKinley Avenue from just north of Lake Shore Drive to Fisher Road has experienced two serious crashes over a three-year period [S12].

The Vision Zero Action Plan 2023-2028 emphasizes systemic change towards safety for all users, including pedestrians, cyclists, motorists, and transit users [S4][S6][S7].
It focuses on redundancy in safety measures, particularly reducing crash severity through factors like vehicle speed [S6][S11].
Given these priorities, Columbus should focus on implementing countermeasures that address priority safety locations, especially those highlighted by the HIN map and COTSP [S8].
This includes:

1. **Traffic Calming Measures**: Implement traffic calming measures at high-risk intersections such as Renner Road & Hilliard Road and Trabue Road & N [S6][S10][S11].
Wilson Road.
These could include speed humps, narrowed lanes, and raised crossings to slow down vehicles [S6][S11].

2. **Pedestrian and Bicycle Infrastructure**: Enhance pedestrian and bicycle infrastructure along McKinley Avenue and other high-risk areas [S4][S6][S11].
This might include adding crosswalks, bike lanes, and protected bike routes to improve safety for vulnerable road users [S4][S6][S11].

3. **Speed Management**: Address excessive speeds on wide, multi-lane streets identified as HIN corridors [S4][S6][S11].
Speed management strategies such as traffic calming measures, reduced speed limits, and enforcement can help reduce the risk of serious crashes [S6][S8][S11].

4. **Public Awareness Campaigns**: Continue community outreach efforts to raise awareness about the importance of safe driving practices and encourage a culture of transportation safety [S3][S4][S11].
Public campaigns can be effective in changing attitudes towards safety and accountability [S3][S4][S11].

5. **Data-Driven Decision Making**: Utilize data from ODOT's HSIP Priority Intersections and the Vision Zero Action Plan to target specific areas for improvement [S2][S3][S10].
The city should focus resources on implementing countermeasures at priority locations based on crash frequency and severity [S8][S11].

By prioritizing these improvements, Columbus can make significant strides toward reducing serious crashes and achieving its vision of zero fatal and serious injury crashes by 2035 [S4][S6][S7].

**What the local evidence does not cover**
- There are no specific areas of concern identified for crashes involving pedestrians and cyclists, which limits targeted improvements [S3][S6][S12].

**Frontier** locality 4 · specific 0 () · citations 0 · figures 0/0 attested

To reduce serious crashes, Columbus should prioritize improvements on its High Injury Network, where a small share of streets accounts for most fatal and serious injury crashes. The evidence from Vision Zero programs generally points to speed management as the most effective lever, through lower speed limits, road diets on wide arterials, narrower lanes and automated enforcement. Pedestrian crossing improvements such as refuge islands, pedestrian hybrid beacons, leading pedestrian intervals and better lighting address the pedestrian deaths that make up a large share of Columbus fatalities. Intersection treatments such as roundabouts and protected left-turn phasing reduce severe angle crashes. Access management on arterials with many driveways reduces conflicts. Protected bike lanes and sidewalk gap closures help vulnerable users. Columbus has already applied some of these on corridors like Cleveland Avenue and Parsons Avenue. The priorities should follow the local crash pattern, which I understand to be dominated by high-speed arterials and night-time pedestrian crashes, but I do not have the current Columbus crash breakdown to confirm that.

## Q6. How have transportation safety trends in Central Ohio changed over the past 5-10 years, and what emerging patterns should planners be aware of?

**RAG** locality 8 · specific 2 (COTSP, Central Ohio Transportation Safety Plan) · citations 11 · figures 6/6 attested

To understand transportation safety trends in Central Ohio over the past 5-10 years, we need to examine specific data and plans that have been updated or revised during this period [S1][S2][S10].
The Metropolitan Transportation Plan (MTP) provides a comprehensive overview of safety trends from 2017 to 2022 [S1][S2][S10].
According to MORPC's report on the MTP, there were significant changes in crash numbers and types [S1][S2][S9].
Specifically, while the total number of crashes decreased by nearly 20% compared to the previous five-year span (2018-2022), the proportion of individuals who were seriously injured increased by 21%, and the proportion of those who died increased by 62% [S1].
This suggests an increase in both the severity and frequency of serious injuries and fatalities [S1][S10].

Additionally, the Vision Zero Columbus Action Plan, which was developed based on the MTP, has also highlighted these trends [S6][S8].
For instance, the plan notes that vulnerable road users accounted for less than 6% of all commuters but made up 53% of all crash fatalities [S1][S7].
This indicates a disproportionate impact on pedestrians and cyclists [S1][S7][S12].
Furthermore, the HIN corridors identified as having dangerous street characteristics—wide, multi-lane streets—have shown high rates of fatal and serious injury crashes [S1][S10].
These findings suggest that planners should be particularly vigilant about these high-risk areas [S1][S4][S10].

The Central Ohio Transportation Safety Plan (COTSP) is another important document that outlines specific strategies and benchmarks for improving transportation safety [S3].
The COTSP identifies priority safety locations and focuses on eliminating fatal and serious injury crashes [S3][S10].
However, it does not include post-construction crash data for the intersection mentioned in S4, meaning its effectiveness cannot be fully measured [S10][S11][S12].
Given this gap, planners need to ensure continuous monitoring and evaluation of safety improvements [S1][S10][S12].

In summary, while there have been some decreases in total crash numbers, the trend towards more severe injuries and deaths remains concerning [S1].
Planners must focus on high-risk areas such as HIN corridors and prioritize safety measures to address these emerging patterns effectively [S10].

**What the local evidence does not cover**
- The Central Ohio Transportation Safety Plan (COTSP) does not include specific benchmarks or measures for reducing fatalities and serious injuries in HIN corridors [S3].

**Frontier** locality 3 · specific 0 () · citations 0 · figures 0/0 attested

Over the past decade, Central Ohio has seen traffic fatalities rise, particularly after 2019, in line with the national pattern during and after the pandemic when speeds increased on emptier roads. Columbus recorded some of its highest fatality counts in 2020 through 2022, with pedestrian deaths a growing share. Serious injuries have been more stable but remain high. Emerging patterns include a larger share of fatalities involving pedestrians, more crashes at night and on arterials with high speeds, growth in crashes involving larger vehicles, and concerns about distracted driving. On the positive side, there have been recent signs of decline in Columbus fatalities, which the city has attributed partly to Vision Zero projects and enforcement. Regionally, suburban growth in Delaware County and around New Albany and Licking County, driven in part by the Intel development, is shifting travel and crash exposure outward. Planners should watch the pedestrian share, speed trends, the effect of larger vehicles and the growth corridors. I do not have the year-by-year counts to quantify these trends.

## Q7. How might projected population, employment, and development growth in Central Ohio change future transportation safety risks?

**RAG** locality 12 · specific 0 () · citations 11 · figures 2/2 attested

The projected population, employment, and development growth in Central Ohio suggest significant changes that could impact future transportation safety risks [S1][S3][S5].
The MTP 2024-2050 projections indicate substantial increases in population and employment density, particularly in downtown Columbus and the southeast and southwest neighborhoods of downtown [S5][S9][S13].
These areas are expected to see significant population growth due to job centers such as Intel's investment in Licking County [S1][S8][S13].

Additionally, the MTP projects a shift towards more mixed-use development patterns, which aligns with strategies outlined by MORPC to reduce short non-vehicular trips through updated zoning codes [S5][S7][S11].
This transition is crucial for enhancing safety on streets and reducing reliance on personal vehicles [S2][S9][S11].
However, the implementation of these plans requires careful coordination among various stakeholders including COTA, MORPC, ODOT, New Albany City Council, and Licking County officials [S8].

Furthermore, the MTP also includes measures aimed at improving accessibility to transit services [S5][S9][S11].
For instance, Figure 12 from the SFY 2026-2029 MORPC Transportation Improvement Program (full document) shows an increase in population density near New Albany, where Intel Corporation plans to invest over $20 billion [S8].
This growth necessitates robust planning to ensure equitable access to this new job center [S1][S3][S13].
The MTP aims to achieve this through comprehensive public engagement processes and strategic investments in infrastructure improvements [S5][S7][S9].

However, the MTP does not explicitly detail how future transportation systems will mitigate safety risks associated with increased vehicular traffic and pedestrian exposure [S4][S9].
The SRTS program mentioned in the MTP Appendix suggests that Safe Routes to School initiatives could improve safety along school routes but do not address broader urban areas [S5][S7][S9].
Additionally, while the TIP (Transportation Improvement Program) funds roadwork and other infrastructure improvements, it does not systematically assess or prioritize safety enhancements based on projected growth patterns [S12].

The HIN (High Injury Network) data from Vision Zero Columbus action plans highlight specific intersections and corridors prone to high injury rates [S4][S5][S9].
However, without detailed crash records for future projections beyond 2023, it is unclear how these findings will be incorporated into long-term planning strategies [S3][S4][S9].
Future studies should focus on identifying high-risk corridors and developing targeted interventions to reduce safety risks as Central Ohio experiences continued growth and development [S1][S5][S11].

**What the local evidence does not cover**
- Future projections of population and employment growth do not include specific metrics on vulnerable road user (VRU) safety impacts [S3][S4][S9].

**Frontier** locality 7 · specific 0 () · citations 0 · figures 3/3 attested

MORPC projects that Central Ohio will grow substantially by 2050, adding well over half a million residents and a large number of jobs, with much of that growth in Franklin County and in suburban and exurban counties such as Delaware, Licking and Union. The Intel semiconductor site near New Albany and associated development will add heavy commuting and freight traffic to the northeast. Growth increases vehicle miles traveled and therefore crash exposure unless travel shifts to transit, walking and cycling, which is one aim of the LinkUS initiative. New development on former rural roads produces mismatches between road design and traffic, with higher speeds and more intersections and driveways. Growth also increases freight and truck traffic on I-70, I-71 and I-270. Where growth concentrates in walkable corridors with transit, exposure per trip can fall, but suburban growth tends to increase severe crash risk. Planners should match roadway design to the new land uses, plan safe pedestrian access as areas urbanize, and update crash forecasts with the regional travel demand model. The specific MORPC forecast numbers should be taken from the current Metropolitan Transportation Plan.

## Q8. What factors affect the time and quality of post-crash emergency response in Central Ohio, and where are the major gaps?

**RAG** locality 4 · specific 0 () · citations 10 · figures 0/0 attested

The time and quality of post-crash emergency response in Central Ohio are significantly influenced by the availability and accessibility of data, as well as the effectiveness of planning strategies [S1][S5][S12].
The City of Columbus's Vision Zero Action Plan 2023-2028 emphasizes transparency and accountability, which includes collecting and analyzing a wide range of data to better understand safety issues [S7].
However, there is no specific mention of how this data is collected or where it is stored for post-crash response times [S5][S7][S11].

Additionally, the RTMC Mobility Study conducted on October 9, 2023, at the Franklin County Engineer Maintenance Facility highlights the importance of public engagement [S11].
While the study involved gathering comments from the public, these responses were not analyzed further regarding their impact on improving emergency response times [S10][S11].
There is a gap in understanding whether the gathered feedback led to actionable changes that could improve response times [S10][S11][S12].

Furthermore, the implementation of countermeasures such as reducing speed limits and incorporating new speed limit standards on HIN corridors (High Injury Network) suggests an effort towards enhancing safety but does not explicitly address the immediate need for more efficient and timely emergency response procedures [S1][S5][S12].
The lack of detailed analysis on how these measures affect response times indicates another area requiring further investigation [S11].

Lastly, while the city aims to increase the use of ITS technologies like HAAS Alert Collision Prevention and flashing yellow arrows, the document does not detail how these systems are integrated into the broader emergency response process [S6][S8].
This integration is crucial for ensuring that emergency responders can effectively utilize these technologies during incidents to reduce response times [S1][S3][S5].

**What the local evidence does not cover**
- No specific mention exists regarding how crash data collected through various plans and studies are utilized to inform and improve emergency response times [S7].
- Detailed analyses of how public engagement efforts have impacted post-crash response times are lacking [S7][S10][S11].
- Implementation details of countermeasures like reduced speed limits and new speed limit standards on HIN corridors do not include any discussion on their effect on emergency response times [S8][S12].
- Integration of Intelligent Transportation Systems (ITS) technologies with emergency response processes is not documented or analyzed [S1][S3][S9].

**Frontier** locality 2 · specific 0 () · citations 0 · figures 1/1 attested

Post-crash emergency response in Central Ohio depends on the Columbus Division of Fire and suburban fire and EMS departments, on 911 dispatch, and on the region's trauma centers, including OhioHealth Grant Medical Center and the Ohio State University Wexner Medical Center, both Level I adult trauma centers, and Nationwide Children's Hospital for pediatric trauma. Response time is affected by congestion on freeways, the distance from stations in growing suburban and rural areas, and access to crash scenes on limited-access highways. Ohio's QuickClear program and ODOT's freeway service patrols aim to clear incidents quickly and reduce secondary crashes. Gaps commonly include longer response times in outlying counties, inconsistent data sharing between EMS and crash records, and limited public reporting of response-time performance. Rural counties in the region may lack nearby trauma care. I do not have Central Ohio response-time statistics, and I am not aware of a single regional assessment of post-crash care, so this is a general picture rather than a documented one.

## Q9. What different types of local data can be combined to understand transportation safety, and what unique information does each type provide?

**RAG** locality 8 · specific 4 (COTSP, Central Ohio Transportation Safety Plan, Renner Road, Trabue Road) · citations 12 · figures 0/0 attested

To understand transportation safety in Central Ohio, various types of local data can be combined to provide a comprehensive view [S4][S5][S12].
The City of Columbus maintains GIS datasets such as the Columbus Curbs, Columbus Guardrails, and Columbus Active Micromobility Network, which offer insights into infrastructure and active transportation facilities [S1][S8].
For instance, the Columbus Curbs dataset provides information on curb locations and conditions, helping to assess their impact on pedestrian safety [S1].
Similarly, the Columbus Guardrails dataset reveals the distribution and condition of guardrails along roads, aiding in understanding how they mitigate crash severity [S3].

The City of Columbus also compiles data from the ODOT Crash Data - 2023 dataset, which contains public crash records for 2023 [S7].
This data is crucial for identifying areas with high crash frequency and severity [S2][S4][S10].
Specifically, the intersection of Renner Road & Hilliard and Trabue Road & N [S10].
Wilson Road were identified as areas of concern based on crash history [S10].
By combining this data with the city's active transportation network (Columbus Active Micromobility Network), planners can gain insight into where these crashes are occurring relative to shared-use paths and sidewalks, providing context on how different modes of transportation interact and contribute to safety issues [S8].

Furthermore, the Central Ohio Transportation Safety Plan (COTSP) serves as a framework for improving safety throughout the region [S13].
Developed by MORPC in collaboration with local agencies, the COTSP identifies significant causes of serious injuries and fatalities on local roadways [S13].
The plan establishes goals and benchmarks for safety improvements and sets up a collaborative framework for enhancing regional safety [S9][S13].
For example, the city's efforts to collect bicycle and pedestrian volume counts through automated devices and short-duration counts provide valuable information on non-motorist activity levels [S11][S12].
These data points help identify trends and prioritize areas for safety improvements [S2][S9].

By integrating datasets such as those from the City of Columbus and MORPC, planners can create a more holistic understanding of transportation safety in Central Ohio [S11][S12][S13].
GIS datasets offer detailed infrastructure information, while crash records and census data on active transportation facilities provide insights into specific crash locations and volumes [S4][S7][S10].
This comprehensive approach enables planners to target interventions effectively and measure their impact over time [S9].

**What the local evidence does not cover**
- Specific trends and volumes of active transportation users on shared-use paths and sidewalks are not quantified, limiting the city's ability to target safety improvements effectively [S8][S9][S12].

**Frontier** locality 3 · specific 0 () · citations 0 · figures 0/0 attested

Several data types combine to explain transportation safety. Police crash reports, in Ohio through the Department of Public Safety and ODOT's crash databases, give location, severity, collision type and contributing factors. Traffic volume counts and vehicle miles traveled provide exposure so crashes can be expressed as rates. Speed data from tube counts or probe vehicles show how fast people actually drive. Roadway inventory data describes lanes, speed limits, signals, sidewalks and lighting, allowing crashes to be linked to design. Pedestrian and bicycle counts, which are often sparse, provide exposure for vulnerable users. Hospital and EMS records capture injuries that police reports miss and describe outcomes. Land use and demographic data from the Census and MORPC help identify equity concerns and where growth will add exposure. Transit ridership and stop data identify where people walk to buses. Public input through surveys and complaint systems captures near-misses and perceived danger. Each type fills a gap the others leave: crash data says what happened, exposure data says how often it could happen, inventory says why, and community data says what people experience. Columbus publishes much of this through its GIS portal and MORPC's data programs.

## Q10. Are there examples in Central Ohio where improving safety for one type of road user created new challenges for another, and what does the evidence show?

**RAG** locality 7 · specific 0 () · citations 10 · figures 2/2 attested

The evidence from Central Ohio demonstrates that improving safety for one type of road user can create new challenges for another [S2][S8][S12].
One notable example is the implementation of the Central Ohio Greenways, which serves as the backbone of the bicycle network and consists primarily of north-south trails or multi-use paths along the region's five major waterways [S7][S12].

In 2009, MORPC (Mid-Ohio Regional Planning Commission) and local partners created a Bike User Map for the region, both in printed map form and an interactive online version [S6][S7].
The map was based on Bicycle Level-of-Comfort (LOC) data, illustrating the usability and comfort of roads for bicycling [S7].
Public input was also used to verify and finalize the information presented on the map [S1][S7][S12].
The LOC categorizes road conditions into Good, Moderate, Poor, and Residential designations [S7].

However, this infrastructure improvement led to increased pedestrian activity along these greenways [S12].
According to the Vision Zero Columbus Action Plan 2023-2028, vulnerable road users accounted for only 6% of all commuters but represented 53% of all crash fatalities [S4][S5].
This highlights the need for additional safety measures to protect pedestrians who are using the newly improved bike facilities [S6][S8][S12].

Additionally, the City of Columbus' COTA (Central Ohio Transit Authority) operators expressed concerns about reduced route frequency impacting their personal safety [S9].
With schedule changes leading to fewer service offerings, operators faced challenges ensuring adequate coverage for passengers, particularly during peak hours when more people use public transit [S9].
These issues underscored the interconnected nature of transportation planning and highlighted how improvements for one user group can affect another [S12].

Furthermore, the implementation of the Central Ohio Greenways network has resulted in significant increases in non-motorist traffic [S6][S7][S12].
The High Injury Network dataset catalog entry indicates that high-injury roadway segments with crash totals and vulnerable road user crash counts have been identified through regular evaluations by MORPC [S3].
This data supports the notion that while improving bicycle infrastructure enhances comfort and safety for cyclists, it also necessitates corresponding enhancements to ensure pedestrian safety and accessibility [S7][S12].

In summary, the Central Ohio Greenways project exemplifies how improvements for one type of road user (bicyclists) create new challenges for another (pedestrians), emphasizing the importance of comprehensive and coordinated transportation planning to address these interdependencies effectively [S12].

**What the local evidence does not cover**
- The High Injury Network dataset catalog entry indicates that high-injury roadway segments with crash totals and vulnerable road user crash counts have been identified through regular evaluations by MORPC. However, the records of these crashes are NOT loaded here, making it impossible to compute rates or trends from them [S3].
- While the Vision Zero Action Plan mentions increased non-motorist activity along greenways, specific data on how this impacts pedestrian safety is lacking, as the records of pedestrian crashes are not included in the knowledge base [S2][S4][S5].

**Frontier** locality 2 · specific 0 () · citations 0 · figures 0/0 attested

There are examples in Central Ohio of safety trade-offs between road users. Road diets and protected bike lanes on corridors such as Summit Street and Fourth Street in Columbus improved safety for cyclists but drew complaints from drivers about congestion and from some businesses about parking and deliveries. Pedestrian signal changes such as leading pedestrian intervals and longer crossing times improve pedestrian safety but add delay for vehicles and buses. Roundabouts, used widely in Dublin and Carmel-style suburbs around Columbus, reduce severe vehicle crashes but can be harder for pedestrians with visual impairments and for cyclists to navigate. Freeway reconstruction that improves motorist safety can worsen conditions for people walking and cycling on cross streets during construction. Truck routing to protect neighborhoods can shift freight onto other streets. The evidence generally shows that the safety gains for vulnerable users outweigh modest increases in vehicle delay, but I do not have before-and-after crash data for specific Columbus projects, so the local evidence on these trade-offs is something I can characterize only in general terms.