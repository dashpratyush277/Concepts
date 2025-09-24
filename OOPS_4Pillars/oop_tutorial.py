"""
Object-Oriented Programming (OOP) Tutorial
==========================================

This tutorial explains the four main concepts of OOP using simple analogies
and Python code examples. Perfect for beginners!

Table of Contents:
1. Encapsulation - "The Car Dashboard"
2. Abstraction - "The TV Remote Control" 
3. Inheritance - "The Animal Family Tree"
4. Polymorphism - "Drawing Different Shapes"
5. Summary Comparison Table
"""

# =============================================================================
# 1. ENCAPSULATION - "The Car Dashboard"
# =============================================================================

print("=" * 60)
print("1. ENCAPSULATION - 'The Car Dashboard'")
print("=" * 60)

"""
ANALOGY: Think of a car's dashboard. You can see the speedometer, fuel gauge,
and temperature, but you can't directly access the engine or fuel tank.
The car "encapsulates" (hides) the complex internal workings while providing
simple controls (steering wheel, pedals) and information displays.

WHAT IT IS: Encapsulation bundles data (attributes) and methods (functions)
together in a class, while hiding internal details from the outside world.
"""

class Car:
    def __init__(self, make, model):
        # Public attributes (accessible from outside)
        self.make = make
        self.model = model
        
        # Private attributes (hidden from outside - use underscore prefix)
        self._fuel_level = 100  # Internal fuel level
        self._engine_running = False  # Internal engine state
        self._speed = 0  # Internal speed
    
    # Public methods (interface for outside world)
    def start_engine(self):
        """Public method to start the car"""
        if self._fuel_level > 0:
            self._engine_running = True
            print(f"{self.make} {self.model} engine started!")
        else:
            print("Cannot start - no fuel!")
    
    def accelerate(self):
        """Public method to speed up"""
        if self._engine_running:
            self._speed += 10
            self._fuel_level -= 2  # Fuel consumption
            print(f"Speed: {self._speed} mph")
        else:
            print("Start the engine first!")
    
    def get_fuel_level(self):
        """Public method to check fuel (controlled access)"""
        return f"Fuel level: {self._fuel_level}%"
    
    def _check_engine_health(self):
        """Private method (internal use only)"""
        return "Engine healthy" if self._engine_running else "Engine off"

# Example usage
print("\n🚗 CAR EXAMPLE:")
my_car = Car("Toyota", "Camry")
print(f"Car: {my_car.make} {my_car.model}")

# We can use public methods
my_car.start_engine()
my_car.accelerate()
print(my_car.get_fuel_level())

# We CANNOT directly access private attributes (this would be bad practice)
# my_car._fuel_level = 0  # This works but breaks encapsulation!

print("\n📊 ENCAPSULATION DIAGRAM:")
print("""
┌─────────────────────────────────────┐
│              CAR CLASS              │
├─────────────────────────────────────┤
│  Public Interface:                  │
│  • make (attribute)                 │
│  • model (attribute)                │
│  • start_engine() (method)          │
│  • accelerate() (method)            │
│  • get_fuel_level() (method)        │
├─────────────────────────────────────┤
│  Private/Internal:                  │
│  • _fuel_level (hidden)             │
│  • _engine_running (hidden)         │
│  • _speed (hidden)                  │
│  • _check_engine_health() (hidden)  │
└─────────────────────────────────────┘
         ↑
    Only public interface
    is accessible from outside
""")

print("\n✅ ENCAPSULATION BENEFITS:")
print("• Data Protection: Internal data is safe from external modification")
print("• Controlled Access: Only specific methods can change internal state")
print("• Easier Maintenance: Changes inside don't affect outside code")
print("• Clear Interface: Users only see what they need to see")

# =============================================================================
# 2. ABSTRACTION - "The TV Remote Control"
# =============================================================================

print("\n" + "=" * 60)
print("2. ABSTRACTION - 'The TV Remote Control'")
print("=" * 60)

"""
ANALOGY: A TV remote control has simple buttons (power, volume, channel),
but you don't need to know about the complex electronics inside the TV.
The remote "abstracts away" all the technical details and gives you
a simple interface to control the TV.

WHAT IT IS: Abstraction hides complex implementation details and shows
only the essential features. It's like a simplified interface.
"""

from abc import ABC, abstractmethod

# Abstract class (like a blueprint for TV remotes)
class TVRemote(ABC):
    def __init__(self, brand):
        self.brand = brand
        self.is_on = False
        self.volume = 50
        self.channel = 1
    
    # Abstract methods (must be implemented by subclasses)
    @abstractmethod
    def power_button(self):
        """Every TV remote must have a power button"""
        pass
    
    @abstractmethod
    def volume_up(self):
        """Every TV remote must have volume control"""
        pass
    
    @abstractmethod
    def change_channel(self, channel):
        """Every TV remote must have channel control"""
        pass
    
    # Concrete method (same for all remotes)
    def get_status(self):
        """All remotes can show status the same way"""
        status = "ON" if self.is_on else "OFF"
        return f"{self.brand} TV: {status}, Volume: {self.volume}, Channel: {self.channel}"

# Concrete implementation (specific TV remote)
class SamsungTVRemote(TVRemote):
    def power_button(self):
        """Samsung-specific power implementation"""
        self.is_on = not self.is_on
        action = "turned ON" if self.is_on else "turned OFF"
        print(f"Samsung TV {action}!")
    
    def volume_up(self):
        """Samsung-specific volume implementation"""
        if self.is_on:
            self.volume = min(100, self.volume + 10)
            print(f"Samsung volume: {self.volume}")
        else:
            print("Turn on TV first!")
    
    def change_channel(self, channel):
        """Samsung-specific channel implementation"""
        if self.is_on:
            self.channel = channel
            print(f"Samsung channel changed to: {self.channel}")
        else:
            print("Turn on TV first!")

# Another concrete implementation
class SonyTVRemote(TVRemote):
    def power_button(self):
        """Sony-specific power implementation"""
        self.is_on = not self.is_on
        action = "activated" if self.is_on else "deactivated"
        print(f"Sony TV {action}!")
    
    def volume_up(self):
        """Sony-specific volume implementation"""
        if self.is_on:
            self.volume = min(100, self.volume + 5)  # Sony increases by 5
            print(f"Sony volume: {self.volume}")
        else:
            print("Activate TV first!")
    
    def change_channel(self, channel):
        """Sony-specific channel implementation"""
        if self.is_on:
            self.channel = channel
            print(f"Sony switched to channel: {self.channel}")
        else:
            print("Activate TV first!")

# Example usage
print("\n📺 TV REMOTE EXAMPLE:")
samsung_remote = SamsungTVRemote("Samsung")
sony_remote = SonyTVRemote("Sony")

# Both remotes work the same way from user's perspective
remotes = [samsung_remote, sony_remote]

for remote in remotes:
    print(f"\nUsing {remote.brand} remote:")
    remote.power_button()
    remote.volume_up()
    remote.change_channel(5)
    print(remote.get_status())

print("\n📊 ABSTRACTION DIAGRAM:")
print("""
┌─────────────────────────────────────┐
│         USER (You)                  │
│    "I want to control the TV"       │
└─────────────┬───────────────────────┘
              │ Simple Interface
              ▼
┌─────────────────────────────────────┐
│        TV REMOTE                    │
│  • power_button()                   │
│  • volume_up()                      │
│  • change_channel()                 │
└─────────────┬───────────────────────┘
              │
              ▼
┌─────────────────────────────────────┐
│    COMPLEX TV INTERNALS             │
│  • Circuit boards                   │
│  • Signal processing                │
│  • Display drivers                  │
│  • Audio amplifiers                 │
│  • Network protocols                │
└─────────────────────────────────────┘

The user doesn't need to know about
the complex internals - just the simple
remote interface!
""")

print("\n✅ ABSTRACTION BENEFITS:")
print("• Simplifies Complexity: Hide technical details from users")
print("• Focus on Essentials: Show only what users need")
print("• Easier to Use: Simple interface for complex functionality")
print("• Flexible Implementation: Can change internals without affecting users")

# =============================================================================
# 3. INHERITANCE - "The Animal Family Tree"
# =============================================================================

print("\n" + "=" * 60)
print("3. INHERITANCE - 'The Animal Family Tree'")
print("=" * 60)

"""
ANALOGY: Think of animals. All animals share basic characteristics (eat, sleep, move),
but dogs have specific traits (bark, fetch) and cats have different traits (meow, climb).
Dogs and cats "inherit" the basic animal behaviors but add their own unique features.

WHAT IT IS: Inheritance allows a class to inherit properties and methods from
another class. It's like a family tree where children get traits from parents.
"""

# Parent class (base class)
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
        self.energy = 100
    
    def eat(self):
        """All animals can eat"""
        self.energy += 20
        print(f"{self.name} is eating. Energy: {self.energy}")
    
    def sleep(self):
        """All animals can sleep"""
        self.energy += 30
        print(f"{self.name} is sleeping. Energy: {self.energy}")
    
    def move(self):
        """All animals can move"""
        self.energy -= 10
        print(f"{self.name} is moving. Energy: {self.energy}")
    
    def make_sound(self):
        """Generic animal sound - to be overridden"""
        print(f"{self.name} makes a generic animal sound")

# Child class (derived class)
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Dog")  # Call parent constructor
        self.breed = breed
        self.tricks_known = []
    
    def make_sound(self):
        """Override parent method with dog-specific behavior"""
        print(f"{self.name} barks: Woof! Woof!")
    
    def fetch(self):
        """Dog-specific method"""
        print(f"{self.name} fetches the ball!")
        self.energy -= 15
    
    def learn_trick(self, trick):
        """Dog-specific method"""
        self.tricks_known.append(trick)
        print(f"{self.name} learned to {trick}!")

# Another child class
class Cat(Animal):
    def __init__(self, name, color):
        super().__init__(name, "Cat")
        self.color = color
        self.lives = 9
    
    def make_sound(self):
        """Override parent method with cat-specific behavior"""
        print(f"{self.name} meows: Meow! Meow!")
    
    def climb(self):
        """Cat-specific method"""
        print(f"{self.name} climbs up the tree!")
        self.energy -= 20
    
    def purr(self):
        """Cat-specific method"""
        print(f"{self.name} purrs contentedly")

# Example usage
print("\n🐕 DOG EXAMPLE:")
buddy = Dog("Buddy", "Golden Retriever")
print(f"Created: {buddy.name} ({buddy.species}, {buddy.breed})")

# Inherited methods from Animal
buddy.eat()
buddy.sleep()
buddy.move()

# Overridden method
buddy.make_sound()

# Dog-specific methods
buddy.fetch()
buddy.learn_trick("sit")
buddy.learn_trick("roll over")

print("\n🐱 CAT EXAMPLE:")
whiskers = Cat("Whiskers", "Orange")
print(f"Created: {whiskers.name} ({whiskers.species}, {whiskers.color})")

# Inherited methods from Animal
whiskers.eat()
whiskers.sleep()

# Overridden method
whiskers.make_sound()

# Cat-specific methods
whiskers.climb()
whiskers.purr()

print("\n📊 INHERITANCE DIAGRAM:")
print("""
                    ANIMAL (Parent Class)
                   /                    \\
                  /                      \\
                 /                        \\
                /                          \\
               /                            \\
              /                              \\
             /                                \\
            /                                  \\
           /                                    \\
          /                                      \\
         /                                        \\
        /                                          \\
       /                                            \\
      /                                              \\
     /                                                \\
    /                                                  \\
   /                                                    \\
  /                                                      \\
 /                                                        \\
/                                                          \\
DOG (Child Class)                                    CAT (Child Class)
├─ Inherits: eat(), sleep(), move()                ├─ Inherits: eat(), sleep(), move()
├─ Overrides: make_sound() → "Woof!"               ├─ Overrides: make_sound() → "Meow!"
├─ Adds: fetch(), learn_trick()                    ├─ Adds: climb(), purr()
└─ Adds: breed, tricks_known                       └─ Adds: color, lives
""")

print("\n✅ INHERITANCE BENEFITS:")
print("• Code Reuse: Don't repeat common functionality")
print("• Hierarchical Organization: Natural parent-child relationships")
print("• Extensibility: Easy to add new types without changing existing code")
print("• Polymorphism: Child classes can be used where parent classes are expected")

# =============================================================================
# 4. POLYMORPHISM - "Drawing Different Shapes"
# =============================================================================

print("\n" + "=" * 60)
print("4. POLYMORPHISM - 'Drawing Different Shapes'")
print("=" * 60)

"""
ANALOGY: Imagine you're an art teacher asking students to "draw a shape."
Each student might draw a circle, square, or triangle, but they're all
following the same instruction: "draw a shape." The same command produces
different results based on the specific type of shape.

WHAT IT IS: Polymorphism allows objects of different classes to be treated
as objects of a common parent class. Same interface, different behavior.
"""

# Parent class
class Shape:
    def __init__(self, name):
        self.name = name
    
    def draw(self):
        """Generic draw method - to be overridden"""
        print(f"Drawing a generic {self.name}")
    
    def get_area(self):
        """Generic area method - to be overridden"""
        return 0

# Child classes with different implementations
class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius
    
    def draw(self):
        """Circle-specific drawing"""
        print(f"Drawing a circle with radius {self.radius}")
        print("    ⭕")
    
    def get_area(self):
        """Circle-specific area calculation"""
        import math
        return math.pi * self.radius ** 2

class Square(Shape):
    def __init__(self, side_length):
        super().__init__("Square")
        self.side_length = side_length
    
    def draw(self):
        """Square-specific drawing"""
        print(f"Drawing a square with side length {self.side_length}")
        print("    ⬜")
    
    def get_area(self):
        """Square-specific area calculation"""
        return self.side_length ** 2

class Triangle(Shape):
    def __init__(self, base, height):
        super().__init__("Triangle")
        self.base = base
        self.height = height
    
    def draw(self):
        """Triangle-specific drawing"""
        print(f"Drawing a triangle with base {self.base} and height {self.height}")
        print("    🔺")
    
    def get_area(self):
        """Triangle-specific area calculation"""
        return 0.5 * self.base * self.height

# Function that demonstrates polymorphism
def draw_all_shapes(shapes):
    """This function works with any Shape object - polymorphism in action!"""
    print("\n🎨 ART CLASS - Drawing All Shapes:")
    print("-" * 40)
    
    total_area = 0
    for shape in shapes:
        # Same method call, different behavior based on actual object type
        shape.draw()
        area = shape.get_area()
        total_area += area
        print(f"Area: {area:.2f}")
        print()
    
    print(f"Total area of all shapes: {total_area:.2f}")

# Example usage
print("\n🔺 SHAPE EXAMPLES:")

# Create different shape objects
shapes = [
    Circle(5),
    Square(4),
    Triangle(6, 8),
    Circle(3),
    Square(7)
]

# Polymorphism in action - same function works with different shape types
draw_all_shapes(shapes)

# Another example - treating all shapes uniformly
print("\n📏 AREA CALCULATION:")
for i, shape in enumerate(shapes, 1):
    print(f"Shape {i}: {shape.name} has area {shape.get_area():.2f}")

print("\n📊 POLYMORPHISM DIAGRAM:")
print("""
┌─────────────────────────────────────┐
│         ART TEACHER                │
│    "Draw all shapes!"               │
└─────────────┬───────────────────────┘
              │ Same command
              ▼
┌─────────────────────────────────────┐
│        draw_all_shapes()            │
│  for shape in shapes:               │
│    shape.draw()  ← Same method call │
│    shape.get_area()                 │
└─────────────┬───────────────────────┘
              │ Different behavior
              ▼
┌─────────────────────────────────────┐
│         SHAPE OBJECTS                │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ │
│  │ Circle  │ │ Square  │ │Triangle │ │
│  │ ⭕      │ │ ⬜      │ │ 🔺      │ │
│  │draw()   │ │draw()   │ │draw()   │ │
│  └─────────┘ └─────────┘ └─────────┘ │
└─────────────────────────────────────┘

Same interface (draw()), different implementations!
""")

print("\n✅ POLYMORPHISM BENEFITS:")
print("• Flexibility: Same code works with different object types")
print("• Extensibility: Easy to add new shapes without changing existing code")
print("• Consistency: Uniform interface for different implementations")
print("• Maintainability: Changes to one shape don't affect others")

# =============================================================================
# 5. SUMMARY COMPARISON TABLE
# =============================================================================

print("\n" + "=" * 80)
print("5. SUMMARY COMPARISON TABLE")
print("=" * 80)

print("""
┌─────────────┬─────────────────────┬─────────────────────┬─────────────────────┐
│   CONCEPT   │     MAIN PURPOSE    │    REAL-WORLD      │    CODE EXAMPLE     │
│             │                     │     ANALOGY        │                     │
├─────────────┼─────────────────────┼─────────────────────┼─────────────────────┤
│             │                     │                     │                     │
│ENCAPSULATION│ Bundle data and     │ Car Dashboard -     │ Private attributes  │
│             │ methods together,   │ hide engine, show   │ (_fuel_level),      │
│             │ hide internal       │ speedometer         │ public methods      │
│             │ details             │                     │ (start_engine())   │
│             │                     │                     │                     │
├─────────────┼─────────────────────┼─────────────────────┼─────────────────────┤
│             │                     │                     │                     │
│ABSTRACTION  │ Hide complexity,    │ TV Remote - simple  │ Abstract class      │
│             │ show only essential │ buttons, complex    │ (TVRemote),         │
│             │ features            │ internals hidden    │ concrete classes    │
│             │                     │                     │ (SamsungTVRemote)   │
│             │                     │                     │                     │
├─────────────┼─────────────────────┼─────────────────────┼─────────────────────┤
│             │                     │                     │                     │
│INHERITANCE  │ Create new classes  │ Animal Family -     │ Parent class        │
│             │ based on existing   │ dogs inherit from   │ (Animal), child     │
│             │ classes             │ animals, add bark   │ classes (Dog, Cat)  │
│             │                     │                     │                     │
├─────────────┼─────────────────────┼─────────────────────┼─────────────────────┤
│             │                     │                     │                     │
│POLYMORPHISM │ Same interface,     │ Art Class - "draw  │ Same method call    │
│             │ different behavior  │ shape" produces    │ (draw()), different │
│             │                     │ different results   │ implementations     │
│             │                     │                     │                     │
└─────────────┴─────────────────────┴─────────────────────┴─────────────────────┘

🎯 KEY DIFFERENCES:

• ENCAPSULATION = "Hide the complexity" (like a car dashboard)
• ABSTRACTION   = "Simplify the interface" (like a TV remote)  
• INHERITANCE   = "Build upon existing" (like animal families)
• POLYMORPHISM  = "Same command, different results" (like drawing shapes)

💡 MEMORY TRICKS:
• Encapsulation = "Capsule" (everything inside, protected)
• Abstraction = "Abstract" (simplified, essential only)
• Inheritance = "Inherit" (get traits from parents)
• Polymorphism = "Poly" (many) + "Morph" (forms) = many forms, same interface
""")

print("\n🎉 CONGRATULATIONS!")
print("You've learned the four pillars of Object-Oriented Programming!")
print("These concepts work together to create maintainable, flexible, and reusable code.")
print("\nNext steps: Try creating your own classes using these concepts!")

if __name__ == "__main__":
    print("\n" + "=" * 80)
    print("RUN THIS TUTORIAL:")
    print("python oop_tutorial.py")
    print("=" * 80)
