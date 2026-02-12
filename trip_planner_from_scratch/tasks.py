from crewai import Task
from textwrap import dedent


# This is an example of how to define custom tasks.
# You can define as many tasks as you want.
# You can also define custom agents in agents.py
class TravelTasks:
    def __tip_section(self):
        return "If you do your BEST WORK, I'll give you a $10,000 commission!"

    def plan_itinerary(self, agent, city, travel_dates, interests):
        return Task(
            description=dedent(
                f"""
                    **Task**: Develop a 7-day travel Itinerary
                    **Description**: Expand the city guide into a full 7-day travel itinerary with detailed pre-day plans,
                                     including weather forecasts , places to eat, packing suggestions, and a
                                     budget breakdown. You MUST suggest actual places to visit, actual hotels 
                                     to stay at, and actual restaurants to eat at. This itinerary should cover all aspects 
                                     of the trip, from arrival to departure, integrating thecity guide informationwith practical
                                     travel logistics.
                    **Parameters**:
                    - City: {city}
                    - Trip Date: {travel_dates}
                    - Traveler Interests: {interests}
                    **Note**: {self.__tip_section()}
                """
            ),
            agent=agent,
        )

    def identify_city(self, agent, origin, cities, interests, travel_dates):
        return Task(
            description=dedent(
                f"""
                    **Task**: Identify the best city for the trip
                    **Description**: Analyze and select the best city for the trip based on specific criteria 
                                     such as weather patterns, sesonal events, and travel costs.
                                     This task invokes comparing multiple cities, considering factors like 
                                     current weather conditions, upcoming cultural or seasonal events, and overall
                                     travel costs. Your final output must be a detailed report on the chosen city,
                                     including actual flight costs, weather forecasts and attractions.
                    **Parameters**:
                    - Origin: {origin}
                    - Cities: {cities}
                    - Trip Date: {travel_dates}
                    - Traveler Interests: {interests}
            
                                       
                    **Note**: {self.__tip_section()}
        """
            ),
            agent=agent,
        )
    
    def gather_city_info(self, agent, interests, city, travel_dates):
        return Task(
            description=dedent(
                f"""
                    **Task**: Gather In-depth city guide Information
                    **Description**: Compile an in-depth guide for the selected city, gathering information 
                    on attractions, restaurants, hotels, local customs, special events and other relevant details.
                    This guide should do researching and compiling information on the selected city, including 
                    hidden gems, cultural hotspots, must-visit landmarks, weather forecasts, and a high level cost
                    **Parameters**:
                    - Cities: {city}
                    - Trip Date: {travel_dates}
                    - Interests: {interests}                  
                    **Note**: {self.__tip_section()}
        """
            ),
            agent=agent,
        )
