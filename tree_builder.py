class EmployeeNode:
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None

class TeamTree:
    def __init__(self):
        self.root = None

    def insert(self, manager_name, employee_name, side, current_node=None):
        if current_node is None:
            current_node = self.root

        if current_node is None:
            print("❌ Error: The team tree is empty.")
            return

        if current_node.name == manager_name:
            if side.lower() == "left":
                if current_node.left is None:
                    current_node.left = EmployeeNode(employee_name)
                    print(f"✅ {employee_name} added to the LEFT of {manager_name}")
                else:
                    print(f"❌ Error: Left side of {manager_name} is already occupied.")
            elif side.lower() == "right":
                if current_node.right is None:
                    current_node.right = EmployeeNode(employee_name)
                    print(f"✅ {employee_name} added to the RIGHT of {manager_name}")
                else:
                    print(f"❌ Error: Right side of {manager_name} is already occupied.")
            else:
                print("❌ Error: Side must be 'left' or 'right'.")
            return

        # Continue searching recursively
        if current_node.left:
            self.insert(manager_name, employee_name, side, current_node.left)
        if current_node.right:
            self.insert(manager_name, employee_name, side, current_node.right)

    def print_tree(self, node=None, level=0):
        if node is None:
            if level == 0:
                node = self.root
            else:
                return

        print("  " * level + f"- {node.name}")
        self.print_tree(node.left, level + 1)
        self.print_tree(node.right, level + 1)

def company_directory():
    team = TeamTree()
    while True:
        print("\n📋 Team Management Menu")
        print("1. Add Team Lead (root)")
        print("2. Add Employee")
        print("3. Print Team Structure")
        print("4. Exit")
        choice = input("Choose an option (1–4): ")

        if choice == "1":
            name = input("Enter team lead's name: ")
            team.root = EmployeeNode(name)
            print(f"✅ {name} added as the team lead.")

        elif choice == "2":
            if team.root is None:
                print("❌ Error: Add a team lead first.")
                continue
            manager = input("Enter the manager's name: ")
            employee = input("Enter the new employee's name: ")
            side = input("Should this employee be on the LEFT or RIGHT of the manager? ")
            team.insert(manager, employee, side)

        elif choice == "3":
            if team.root is None:
                print("❌ Error: No team lead found. Add one first.")
            else:
                print("\n🌳 Current Team Structure:")
                team.print_tree()

        elif choice == "4":
            print("👋 Good Bye!")
            break

        else:
            print("❌ Invalid option. Please choose between 1 and 4.")

# Run the CLI program
company_directory()


# Working with recursive insertion in the TeamTree class gave me a much clearer understanding of how recursion can be used to traverse and manipulate hierarchical data structures like trees.
#  Initially, it felt abstract, but breaking it down step by step helped me with seeing the logic more clearly.
#  The recursive strategies I used are very powerful. Rather than using loops or managing a stack manually, the function relies on Python’s call stack to explore the tree.
#  Each recursive call handles a smaller part of the overall structure, and once the right place is found and the new node is added, the rest of the calls naturally finish and return.
#  When working with a recursive insertion you should start with a base case. Check if the node is None, or if the manager has been found. It is also important to break the problem down, keep calling the function on smaller parts of the tree.
#  Also let the system handle the stack, I didn’t need to manage state across function calls. Python did it for me, understanding this recursive pattern gave me more confidence in working with trees and showed me how recursion can make complex tasks feel clean and elegant when used properly. 

# One of the first problems I encountered was locating the correct insertion point when the specified manager didn’t actually exist in the tree. 
# The recursive search would methodically check every branch left and right, only to return empty-handed if the manager was never found. I realized how easy it is to lose track of the outcome without a clear return value or flag to signal success. This made me appreciate the importance of using side effects, like printing an error message.
#  I learned how crucial it is to verify that left or right is actually unoccupied before inserting. Another lesson came from handling user input. I hadn’t initially considered how simple input inconsistencies, like extra spaces or incorrect capitalization could prevent valid insertions.
#  It became clear that normalizing input and validating expected values like "left" or "right" were critical steps for making the program more reliable and user-friendly. 

# Trees might become preferable when data naturally forms hierarchies, nested relationships, or when you need efficient ordered access that respects a parent–child structure.
#  Trees let you represent containment, precedence, branching decisions, and ordered indexing in ways that arrays, lists, or hash tables cannot match without additional bookkeeping.
#  Some examples are, org charts, file systems, decision trees, etc. 