class Person:
    '''
    A class representing a person in a social network.
    Attributes:
        name (str): The name of the person.
        friends (list): A list of friends (Person objects).
    Methods:
        add_friend(friend): Adds a friend to the person's friend list.
   '''
    
    def __init__(self, name):
        self.name = name
        self.friends = []

    def add_friend(self, friend):
        """
        Adds a friend to this person's friends list.
        Prevents duplicate friendships.
        """
        if friend not in self.friends:
            self.friends.append(friend)


class SocialNetwork:
    '''
    A class representing a social network.
    Attributes:
        people (dict): A dictionary mapping names to Person objects.
    Methods:
        add_person(name): Adds a new person to the network.
        add_friendship(person1_name, person2_name): Creates a friendship between two people.
        print_network(): Prints the names of all people and their friends.
    '''
    
    def __init__(self):
        self.people = {}

    def add_person(self, name):
        """
        Adds a new person to the network.
        Prevents duplicate people.
        """
        if name in self.people:
            print(f"{name} already exists in the network.")
        else:
            self.people[name] = Person(name)

    def add_friendship(self, person1_name, person2_name):
        """
        Creates a bidirectional friendship between two people.
        Prints an error message if either person does not exist.
        """
        if person1_name not in self.people:
            print(f"Friendship not created. {person1_name} doesn't exist!")
            return

        if person2_name not in self.people:
            print(f"Friendship not created. {person2_name} doesn't exist!")
            return

        person1 = self.people[person1_name]
        person2 = self.people[person2_name]

        person1.add_friend(person2)
        person2.add_friend(person1)

    def print_network(self):
        """
        Prints each person and their list of friends.
        """
        for person in self.people.values():
            friend_names = [friend.name for friend in person.friends]
            friends_string = ", ".join(friend_names)
            print(f"{person.name} is friends with: {friends_string}")


# Test your code here
# -------------------------
# TESTING THE NETWORK
# -------------------------

if __name__ == "__main__":

    network = SocialNetwork()

    # Add people
    network.add_person("Alex")
    network.add_person("Jordan")
    network.add_person("Morgan")
    network.add_person("Taylor")
    network.add_person("Casey")
    network.add_person("Riley")

    # Test duplicate person
    network.add_person("Alex")

    # Create friendships (at least 8)
    network.add_friendship("Alex", "Jordan")
    network.add_friendship("Alex", "Morgan")
    network.add_friendship("Jordan", "Taylor")
    network.add_friendship("Morgan", "Casey")
    network.add_friendship("Taylor", "Riley")
    network.add_friendship("Casey", "Riley")
    network.add_friendship("Morgan", "Riley")
    network.add_friendship("Alex", "Taylor")

    # Test edge case: non-existent person
    network.add_friendship("Jordan", "Johnny")

    # Print final network
    network.print_network()


"""A graph is the correct data structure to represent a social network because
social relationships are naturally modeled as nodes (people) connected by
edges (friendships). In this implementation, each Person object acts as a
node, and friendships are stored using an adjacency list structure. This
allows each person to maintain a dynamic list of their connections. Since
friendships are bidirectional, the graph is undirected, meaning both users
must reference each other.

A simple list would not work well because lists do not inherently represent
relationships between elements. We would have to manually track connections
separately, which becomes inefficient and difficult to manage as the network
grows. A tree structure would also be inappropriate because trees enforce a
hierarchical parent-child relationship. Social networks are not hierarchical;
they contain cycles and complex interconnections, which trees cannot properly
represent.

Using an adjacency list provides efficient performance for adding people and
creating friendships. Adding a person is O(1) because it involves inserting
into a dictionary. Adding a friendship is also efficient because it only
requires appending to two lists. Printing the network requires iterating
through all users and their friends, which is O(n + e), where n is the number
of people and e is the number of friendships. Overall, the adjacency list
balances simplicity, performance, and flexibility for modeling real-world
social systems.
"""
