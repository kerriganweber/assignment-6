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
