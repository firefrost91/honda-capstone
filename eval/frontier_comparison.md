# Local RAG vs frontier model, same ten questions

RAG: mlx-community/Qwen2.5-3B-Instruct-4bit with the Central Ohio corpus. Frontier: Claude Fable 5.1 (claude-fable-5-1), no tools, no retrieval.

| metric | local RAG | frontier (memory) |
|---|---|---|
| local terms per answer | 8.0 | 5.2 |
| specific local terms (corridors, plans, projects) | 1.9 | 0.0 |
| verified citations per answer | 9.0 | 0.0 |
| distinct local documents per answer | 6.5 | 0 |
| numeric figures per answer | 2.6 | 1.4 |
| share of figures found in the corpus | 0.92 | 1.0 |
| answers naming their limits | 1.0 | 0.9 |
| words | 505.4 | 178.3 |
| groundedness (RAG verification) | 1.0 | not checkable |

## Q1. What transportation safety issues are currently receiving attention in Columbus and Central Ohio?

**RAG** locality 10 · specific 2 (COTSP, Central Ohio Transportation Safety Plan) · citations 11 · figures 1/1 attested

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

**Frontier** locality 15 · specific 0 () · citations 0 · figures 2/2 attested

Columbus and Central Ohio are focused on several transportation safety issues. The City of Columbus adopted a Vision Zero program with the goal of eliminating traffic deaths and serious injuries, and it maintains a High Injury Network identifying the corridors where most severe crashes occur, typically wide arterials such as Cleveland Avenue, Morse Road, Broad Street, Livingston Avenue and Parsons Avenue. Pedestrian fatalities have been a persistent concern; Columbus has recorded dozens of pedestrian deaths per year, and the city has responded with crossing improvements, lighting and speed management. Speeding is a major focus, with lower speed limits in some neighborhoods and discussions about automated enforcement. The Mid-Ohio Regional Planning Commission (MORPC) sets regional safety performance targets for fatalities and serious injuries as required by federal rules and runs a regional safety program. The Ohio Department of Transportation (ODOT) has been rebuilding the I-70/I-71 interchange downtown, which has long been one of the state's highest-crash locations. Other themes include distracted driving, impaired driving, bicycle safety as the city expands its bikeway network, and safety around transit as COTA pursues the LinkUS bus rapid transit corridors. I do not have access to the latest annual report figures, so specific counts and years should be checked against Vision Zero Columbus and MORPC publications.

## Q2. Are there examples in Columbus where past transportation infrastructure decisions had long-term impacts on local communities? What can we learn from them?

**RAG** locality 8 · specific 0 () · citations 9 · figures 2/2 attested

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

**Frontier** locality 4 · specific 0 () · citations 0 · figures 3/3 attested

Yes. The clearest example is the construction of Interstates 70 and 71 through the near east side in the 1960s, which cut through the King-Lincoln Bronzeville neighborhood, a historically Black commercial and cultural district centered on Long Street and Mt. Vernon Avenue. The highway displaced residents and businesses and severed the neighborhood from downtown; decades later the Long Street Bridge was rebuilt with a cultural wall and a cap intended to reconnect the area, and the ongoing I-70/I-71 reconstruction includes similar reconnection elements. The lessons are that highway routing decisions have effects lasting generations, that the costs fell disproportionately on lower-income and minority neighborhoods, and that later reconnection is expensive and only partially repairs the damage. Similar dynamics occurred with I-670 and Hanford Village, and with urban renewal around the Market-Mohican area. For current planning the implication is to evaluate projects for community severance and environmental justice impacts up front, and to involve affected residents early. I am recalling this from general knowledge rather than from specific Columbus planning documents.

## Q3. Based on available local evidence, what information is still missing before recommending a safety improvement for a specific area in Columbus?

**RAG** locality 9 · specific 2 (Renner Road, Trabue Road) · citations 10 · figures 0/0 attested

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

**Frontier** locality 2 · specific 0 () · citations 0 · figures 0/0 attested

Before recommending a safety improvement for a specific Columbus location, a planner would typically need several kinds of information that are often missing. First, detailed crash records for the location over several years, with severity, collision type, time of day and lighting conditions, so the countermeasure matches the crash pattern. Second, exposure data such as traffic volumes, pedestrian and bicycle counts, and speed studies, since crash counts alone cannot be turned into rates or compared across sites. Third, roadway inventory details such as lane configuration, signal timing, crossing distances, sight lines and lighting. Fourth, community input about near-misses and perceived safety, which crash data alone does not capture. Fifth, information about planned development and traffic growth that could change conditions, and about utility, right-of-way and drainage constraints that affect feasibility. Finally, cost estimates and the expected crash reduction from candidate countermeasures, usually from FHWA crash modification factors. Columbus and MORPC hold much of this data, but pedestrian counts, speed data and post-construction evaluations are commonly the thinnest. I cannot say which specific data sets exist for a given intersection without access to local records.

## Q4. Are there past transportation projects in Columbus that took longer or cost more than originally expected? What can we learn from these cases about local factors that should be considered in future projects?

**RAG** locality 10 · specific 2 (COTSP, Central Ohio Transportation Safety Plan) · citations 7 · figures 2/2 attested

Note: the figures cited to [S1] are synthetic placeholder output from stub metric tools, not measured data.

The local evidence suggests that there have been instances where transportation projects in Columbus and Central Ohio deviated from their original budgets and timelines [S7][S11]. One notable example is the TIP (Transportation Improvement Program) projects, which often exceed initial projections [S7][S9][S11]. For instance, the 629 program, aimed at funding public roadwork improvements supporting new developments, received $15.2 million statewide for FY 2024 but this amount may need to increase due to the increasing burden on developers to pay for infrastructure changes needed by new developments [S7].

Furthermore, the Safe Routes to School (SRTS) program, funded through federal grants, has shown variability in its implementation costs [S7][S9]. The MTP assumes modest growth in fair revenues based on COTA's projected ridership for existing bus services and projected ridership from the Long-Range Transit Plan [S9]. However, the actual cost of implementing SRTS projects might differ significantly from these projections, especially considering the need for additional funds to support growing passenger numbers and fare increases [S7][S9][S11].

Additionally, the Central Ohio Transportation Safety Plan (COTSP), developed to improve safety along corridors identified as high-risk by the High Injury Network (HIN), indicates significant variations in project costs [S1][S7][S11]. While the plan aims to reduce crash rates, the specific costs and timelines for individual projects are not detailed [S11]. This suggests that while the overall strategy is robust, the precise financial implications can vary widely depending on local conditions and unforeseen challenges during construction [S2][S11].

These examples highlight the importance of considering local factors such as community resistance, budget constraints, and unexpected expenses when planning future transportation projects [S2][S3][S11]. Future projects should include more comprehensive cost estimates and contingency plans to account for potential deviations from initial budgets and timelines [S6][S7][S11]. Additionally, engaging with communities early and often can help identify issues and address them proactively, reducing the likelihood of costly delays and overruns [S2][S3].

**What the local evidence does not cover**
- Future allocation of change scenarios under different conditions (e.g., No-Build vs. full TIP implementation) are not detailed, making it difficult to assess the impact on transportation system performance [S3][S6][S11].

**Frontier** locality 10 · specific 0 () · citations 0 · figures 5/5 attested

Several Columbus-area projects have run longer or cost more than planned. The I-70/I-71 downtown split reconstruction has been underway in phases since the early 2010s, with total cost estimates rising well past the original figures and the schedule extended into the 2030s because of its complexity, phasing around traffic, and funding availability. The I-270/US-23 interchange and the US-33/I-270 work in Dublin also saw cost growth. The Columbus Crossroads project and the Scioto Peninsula greenway work had scope and budget changes. Common local factors include aging utilities under downtown streets, the need to maintain traffic on heavily used freeways during construction, soil and groundwater conditions near the Scioto and Olentangy rivers, coordination among ODOT, the city and MORPC, and inflation in construction costs, which was severe after 2021. The lessons are to carry realistic contingencies, to phase large projects, and to resolve utilities and right-of-way early. I am not able to quote the original and final cost figures reliably from memory, so these should be verified with ODOT project pages.

## Q5. If Columbus wants to reduce serious crashes, what types of transportation improvements should it prioritize based on local evidence?

**RAG** locality 7 · specific 0 () · citations 7 · figures 1/2 attested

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

**Frontier** locality 4 · specific 0 () · citations 0 · figures 0/0 attested

To reduce serious crashes, Columbus should prioritize improvements on its High Injury Network, where a small share of streets accounts for most fatal and serious injury crashes. The evidence from Vision Zero programs generally points to speed management as the most effective lever, through lower speed limits, road diets on wide arterials, narrower lanes and automated enforcement. Pedestrian crossing improvements such as refuge islands, pedestrian hybrid beacons, leading pedestrian intervals and better lighting address the pedestrian deaths that make up a large share of Columbus fatalities. Intersection treatments such as roundabouts and protected left-turn phasing reduce severe angle crashes. Access management on arterials with many driveways reduces conflicts. Protected bike lanes and sidewalk gap closures help vulnerable users. Columbus has already applied some of these on corridors like Cleveland Avenue and Parsons Avenue. The priorities should follow the local crash pattern, which I understand to be dominated by high-speed arterials and night-time pedestrian crashes, but I do not have the current Columbus crash breakdown to confirm that.

## Q6. How have transportation safety trends in Central Ohio changed over the past 5-10 years, and what emerging patterns should planners be aware of?

**RAG** locality 3 · specific 2 (COTSP, Central Ohio Transportation Safety Plan) · citations 11 · figures 11/11 attested

Note: the figures cited to [S1] are synthetic placeholder output from stub metric tools, not measured data.

To understand how transportation safety trends in Central Ohio have evolved over the past 5-10 years, we need to examine both historical data and recent developments highlighted in various documents [S3][S7][S9]. Starting with the more comprehensive reports, the MORPC State of Safety Report 2017-2021 shows a significant increase in traffic fatalities during the period 2013-2017 [S2][S11][S12]. Specifically, there was an increase of 27.8 percent in traffic fatalities within Central Ohio between these two years [S3][S6][S9]. Additionally, serious injuries decreased by slightly more than 4 percent, indicating a shift towards more severe crashes [S3][S9][S12].

The trend continued into the next five-year period (2018-2022), as shown in the Central Ohio Transportation Safety Plan (2019) [S2][S3][S9]. The plan reported a total of 162,384 crashes involving 402,302 individuals over the five years [S1][S7][S12]. However, the number of people killed increased by 62 percent compared to the previous five-year span, while those suffering serious, life-changing injuries increased by 21 percent [S2][S9][S12]. This suggests that the severity of crashes has worsened over time [S1][S3][S12].

Furthermore, the document from the Central Ohio Transportation Safety Plan (2019) highlights specific categories of crashes that experienced significant increases [S3][S6][S9]. These include rear-end crashes, which saw a 37 percent increase, and crashes involving older drivers (65+ years old), experiencing a 44 percent increase [S1][S8][S12]. Pedestrian fatalities also showed a concerning trend with a 62 percent increase over the same period [S6][S9][S12].

Emerging technologies pose another critical challenge for planners [S10]. According to the Central Ohio Transportation Safety Plan - Executive Summary (2019), motorcyclists had a similarly high rate of serious injury or fatality at 19 percent [S3][S9][S10]. Additionally, the COTSP (Central Ohio Transportation Safety Plan) identified emerging technologies as one of its fourth emphasis areas [S10]. This indicates that new mobility options such as electric scooters and bicycles are becoming more prevalent on Central Ohio streets, potentially increasing safety risks if not adequately addressed [S3][S9][S10].

In summary, transportation safety trends in Central Ohio have shown an alarming rise in traffic fatalities and severe injuries over the past decade [S3][S6][S9]. The shift towards more severe crashes is particularly concerning, especially given the significant increases in fatal and serious injury crashes involving older drivers and pedestrians [S6][S8][S9]. As planners move forward, they must be vigilant about these emerging patterns and address them through comprehensive safety measures [S3][S4][S10].

**What the local evidence does not cover**
- The document does not specify when or how the severity index of 3.85 EPDO per crash was calculated, leaving room for further analysis [S1][S11].

**Frontier** locality 3 · specific 0 () · citations 0 · figures 0/0 attested

Over the past decade, Central Ohio has seen traffic fatalities rise, particularly after 2019, in line with the national pattern during and after the pandemic when speeds increased on emptier roads. Columbus recorded some of its highest fatality counts in 2020 through 2022, with pedestrian deaths a growing share. Serious injuries have been more stable but remain high. Emerging patterns include a larger share of fatalities involving pedestrians, more crashes at night and on arterials with high speeds, growth in crashes involving larger vehicles, and concerns about distracted driving. On the positive side, there have been recent signs of decline in Columbus fatalities, which the city has attributed partly to Vision Zero projects and enforcement. Regionally, suburban growth in Delaware County and around New Albany and Licking County, driven in part by the Intel development, is shifting travel and crash exposure outward. Planners should watch the pedestrian share, speed trends, the effect of larger vehicles and the growth corridors. I do not have the year-by-year counts to quantify these trends.

## Q7. How might projected population, employment, and development growth in Central Ohio change future transportation safety risks?

**RAG** locality 11 · specific 2 (COTSP, Central Ohio Transportation Safety Plan) · citations 11 · figures 3/3 attested

Note: the figures cited to [S1] are synthetic placeholder output from stub metric tools, not measured data.

The projections of population, employment, and development growth outlined in various documents suggest significant changes to Central Ohio's urban landscape and associated transportation safety risks [S5]. The MTP 2024-2050 forecasts indicate a substantial increase in population and employment, particularly in the downtown area and surrounding neighborhoods [S9][S11]. For instance, Figure 11 on page 530 of the SFY 2026-2029 MORPC Transportation Improvement Program (full document) shows an increase in population density in Delaware County by Traffic Analysis Zones (TAZs), especially in areas west of US-23 and around Westerville Central High School [S7].

These demographic shifts are expected to lead to increased traffic volumes and higher congestion levels, which could exacerbate existing safety issues such as pedestrian and cyclist injuries [S2][S5][S11]. The Central Ohio Transportation Safety Plan (COTSP) highlights the need for proactive measures to address these challenges [S5][S9]. For example, the COTSP states that Central Ohio is experiencing rapid population growth, which increases the region’s risk of transportation safety-related injuries and fatalities [S5]. Given the projected job centers near New Albany due to Intel Corporation investments, there will be additional pressure on local infrastructure and transit systems [S2][S12][S13].

Furthermore, the MTP 2024-2050 Appendix: Environmental Justice Technical Analysis indicates that while the No-Build scenario does not show significant disproportionate impacts, the MTP projections suggest more uniform gains in job accessibility by both auto and transit modes [S11]. This suggests that future development will likely include more mixed-use developments with a greater emphasis on walkability and transit connectivity [S2][S9][S11]. However, without adequate planning and investment in safety infrastructure, this trend could pose new risks to vulnerable road users like pedestrians and cyclists [S3][S5][S11].

The HIN data from the VRU (High Injury Network) analysis also shows that high-risk corridors and intersections are concentrated in densely populated urban areas, including downtown Columbus and surrounding neighborhoods [S5]. As these areas continue to grow, the potential for increased crash frequency and severity becomes more pronounced [S1][S2][S5]. Therefore, it is crucial for planners and policymakers to integrate safety considerations into all phases of urban development and infrastructure planning to mitigate these future safety risks [S5][S8][S9].

In summary, the anticipated growth in population, employment, and development in Central Ohio, particularly in densely populated urban areas, will increase traffic volumes and congestion levels [S5]. Without proactive measures to enhance safety infrastructure and ensure equitable access to transportation options, these changes could lead to an increase in transportation-related injuries and fatalities [S5][S11]. The existing plans and strategies, such as the COTSP and the MTP 2024-2050, must be strengthened to address these emerging challenges effectively [S11].

**What the local evidence does not cover**
- Future development nearby is noted but future crash projections based on these developments are not included in the current analysis [S1][S6][S11].

**Frontier** locality 7 · specific 0 () · citations 0 · figures 3/3 attested

MORPC projects that Central Ohio will grow substantially by 2050, adding well over half a million residents and a large number of jobs, with much of that growth in Franklin County and in suburban and exurban counties such as Delaware, Licking and Union. The Intel semiconductor site near New Albany and associated development will add heavy commuting and freight traffic to the northeast. Growth increases vehicle miles traveled and therefore crash exposure unless travel shifts to transit, walking and cycling, which is one aim of the LinkUS initiative. New development on former rural roads produces mismatches between road design and traffic, with higher speeds and more intersections and driveways. Growth also increases freight and truck traffic on I-70, I-71 and I-270. Where growth concentrates in walkable corridors with transit, exposure per trip can fall, but suburban growth tends to increase severe crash risk. Planners should match roadway design to the new land uses, plan safe pedestrian access as areas urbanize, and update crash forecasts with the regional travel demand model. The specific MORPC forecast numbers should be taken from the current Metropolitan Transportation Plan.

## Q8. What factors affect the time and quality of post-crash emergency response in Central Ohio, and where are the major gaps?

**RAG** locality 4 · specific 1 (Central Ohio Transportation Safety Plan) · citations 7 · figures 3/4 attested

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

**Frontier** locality 2 · specific 0 () · citations 0 · figures 1/1 attested

Post-crash emergency response in Central Ohio depends on the Columbus Division of Fire and suburban fire and EMS departments, on 911 dispatch, and on the region's trauma centers, including OhioHealth Grant Medical Center and the Ohio State University Wexner Medical Center, both Level I adult trauma centers, and Nationwide Children's Hospital for pediatric trauma. Response time is affected by congestion on freeways, the distance from stations in growing suburban and rural areas, and access to crash scenes on limited-access highways. Ohio's QuickClear program and ODOT's freeway service patrols aim to clear incidents quickly and reduce secondary crashes. Gaps commonly include longer response times in outlying counties, inconsistent data sharing between EMS and crash records, and limited public reporting of response-time performance. Rural counties in the region may lack nearby trauma care. I do not have Central Ohio response-time statistics, and I am not aware of a single regional assessment of post-crash care, so this is a general picture rather than a documented one.

## Q9. What different types of local data can be combined to understand transportation safety, and what unique information does each type provide?

**RAG** locality 10 · specific 4 (COTSP, Central Ohio Transportation Safety Plan, Renner Road, Trabue Road) · citations 10 · figures 1/1 attested

Note: the figures cited to [S1] are synthetic placeholder output from stub metric tools, not measured data.

To understand transportation safety in Central Ohio, various types of data need to be combined and analyzed [S9][S11]. The most comprehensive source of crash data is the ODOT Crash Data - 2023 dataset, which provides detailed records of crashes from 2023 [S5]. This data includes crash location, crash type, severity, roadway characteristics, and more (S5) [S1][S5][S8]. However, it is important to note that while this dataset offers valuable insights into crash patterns, its coverage is limited to the year 2023 [S5][S11].

For a broader understanding of traffic volumes and volumes of non-motorized users, the Central Ohio Transportation Safety Plan (COTSP) serves as a significant resource [S11]. COTSP presents information on various strategies aimed at improving data collection efforts, including partnerships with law enforcement agencies and collaborations between state and local governments (S11) [S11].

Additionally, the Central Ohio Transit Authority (COTA) plays a crucial role in providing data on transit usage and mobility trends [S11]. For instance, the annual average daily traffic (AADT) data, available through the ODOT Traffic Volume (AADT) dataset, helps estimate vehicle-miles travelled and can provide context for traffic volume analysis (S4) [S4]. While these datasets offer different perspectives, they complement each other by providing comprehensive views of transportation systems [S9][S11][S12].

Furthermore, the High Injury Network (HIN) studies conducted by the Central Ohio Engineer's Office highlight specific areas of concern based on crash frequency and severity [S1][S6][S11]. These studies identify intersections such as Renner Road & Hilliard Rome Road and Trabue Road & N. Wilson Road as high-risk zones due to frequent crashes (S8) [S8]. This localized data provides actionable insights into specific road segments requiring attention [S3][S8][S11].

The FHWA safety performance measures and AASHTO Highway Safety Manual network screening methodologies are also essential tools for identifying high-crash locations [S6][S9]. The synthetic metric tool 'crash_profile' generated by the stub analytics tool offers detailed crash profiles that include fatal, serious injury, and minor injury crashes per 100 million vehicle miles travelled (S1) [S1]. By combining this data with HIN studies and regional crash patterns, planners can gain deeper insights into the most critical safety issues affecting Central Ohio roads [S7][S9][S11].

In summary, a combination of crash data from the ODOT Crash Data - 2023, transit usage statistics from COTA, and localized HIN studies enables a more holistic understanding of transportation safety in Central Ohio [S5][S11]. Each dataset contributes unique information, enhancing our ability to address safety concerns effectively [S7][S9][S11].

**What the local evidence does not cover**
- The document does not provide specific data on the effectiveness of partnerships with law enforcement agencies or their impact on reducing traffic crashes [S11].

**Frontier** locality 3 · specific 0 () · citations 0 · figures 0/0 attested

Several data types combine to explain transportation safety. Police crash reports, in Ohio through the Department of Public Safety and ODOT's crash databases, give location, severity, collision type and contributing factors. Traffic volume counts and vehicle miles traveled provide exposure so crashes can be expressed as rates. Speed data from tube counts or probe vehicles show how fast people actually drive. Roadway inventory data describes lanes, speed limits, signals, sidewalks and lighting, allowing crashes to be linked to design. Pedestrian and bicycle counts, which are often sparse, provide exposure for vulnerable users. Hospital and EMS records capture injuries that police reports miss and describe outcomes. Land use and demographic data from the Census and MORPC help identify equity concerns and where growth will add exposure. Transit ridership and stop data identify where people walk to buses. Public input through surveys and complaint systems captures near-misses and perceived danger. Each type fills a gap the others leave: crash data says what happened, exposure data says how often it could happen, inventory says why, and community data says what people experience. Columbus publishes much of this through its GIS portal and MORPC's data programs.

## Q10. Are there examples in Central Ohio where improving safety for one type of road user created new challenges for another, and what does the evidence show?

**RAG** locality 8 · specific 4 (COTSP, Central Ohio Transportation Safety Plan, Renner Road, Trabue Road) · citations 7 · figures 0/0 attested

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

**Frontier** locality 2 · specific 0 () · citations 0 · figures 0/0 attested

There are examples in Central Ohio of safety trade-offs between road users. Road diets and protected bike lanes on corridors such as Summit Street and Fourth Street in Columbus improved safety for cyclists but drew complaints from drivers about congestion and from some businesses about parking and deliveries. Pedestrian signal changes such as leading pedestrian intervals and longer crossing times improve pedestrian safety but add delay for vehicles and buses. Roundabouts, used widely in Dublin and Carmel-style suburbs around Columbus, reduce severe vehicle crashes but can be harder for pedestrians with visual impairments and for cyclists to navigate. Freeway reconstruction that improves motorist safety can worsen conditions for people walking and cycling on cross streets during construction. Truck routing to protect neighborhoods can shift freight onto other streets. The evidence generally shows that the safety gains for vulnerable users outweigh modest increases in vehicle delay, but I do not have before-and-after crash data for specific Columbus projects, so the local evidence on these trade-offs is something I can characterize only in general terms.