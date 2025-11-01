**Urban EMS Dispatch Performance Simulation**

This project simulates a city-wide Emergency Medical Service (EMS) dispatch system.
It models how emergency calls are handled, from dispatching ambulances to tracking performance, and demonstrates key operations research and system design concepts such as queueing, resource allocation, and performance optimization.

*Overview*

The simulation represents how emergency medical calls are received and managed in an urban setting:

Emergency calls arrive randomly across the city.

The nearest available ambulance is dispatched to each incident.

After completing service, the ambulance returns to an idle state, ready for the next call.

Throughout the simulation, performance metrics such as average response time, ambulance utilization, and calls handled per day are tracked.

**Key Performance Goals**

The system aims to balance speed and efficiency by optimizing the following objectives:

Minimize average response time

Minimize 95th percentile response time (ensure relibility under high demand)

Maximize throughput — total calls successfully served per day

Maintain ambulance utilization within the optimal range of 60–85%


*How to run*
python data/generate_synthetic.py