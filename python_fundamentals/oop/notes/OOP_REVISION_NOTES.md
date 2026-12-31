# Python OOP Revision Notes

> Practical reference for the Cloud Resource Management System capstone.
>
> The project simulates cloud resource management. It does not call Azure APIs or create real Azure resources.

## 1. What is object-oriented programming?

Object-oriented programming (OOP) organizes a program around **objects**. An object combines:
- **State**: data stored in attributes.
- **Behaviour**: operations implemented as methods.

A class defines the structure and behaviour; an object is an instance created from that class.

```python
class VirtualMachine:
    def __init__(self, name, vm_size):
        self.name = name
        self.vm_size = vm_size

vm = VirtualMachine("vm-dev-001", "Standard_D2s_v3")
```

Here, `VirtualMachine` is the class and `vm` is an object (instance).

## 2. Classes, objects, attributes and methods

### Class
A class is a blueprint for creating objects.

### Object / instance
An object is a concrete instance of a class. Different instances can have different attribute values.

```python
vm1 = VirtualMachine("vm-dev-001", "Standard_D2s_v3")
vm2 = VirtualMachine("vm-prod-001", "Standard_D8s_v3")
```

Both objects use the same class but represent different virtual machines.

### Attributes
Attributes hold an object's state.

- Instance attributes belong to an individual object, usually assigned through `self` in `__init__`.
- Class attributes are defined directly in the class body and are shared through the class unless shadowed on an instance.

Be careful with mutable class attributes such as lists and dictionaries: all instances can end up sharing the same object. Prefer creating per-instance mutable values inside `__init__`.

### Methods
Methods define behaviour. An instance method receives the current instance as its first parameter, conventionally named `self`.

`self` is not a Python keyword. It is the conventional name for the instance reference.

## 3. `__init__` and `self`

`__init__` initializes an instance after Python has created it. It is commonly called the constructor, although technically `__new__` is responsible for creating the instance.

```python
class CloudResource:
    def __init__(self, name, subscription_id, resource_group, location, tags):
        self.name = name
        self.subscription_id = subscription_id
        self.resource_group = resource_group
        self.location = location
        self.tags = tags
        self.resource_id = None
        self.status = "pending"
```

Important points:
- `self.name` is an instance attribute.
- `name` is a parameter/local name used to supply its initial value.
- Each instance gets its own attributes.
- `self` lets methods access and update the current object's state.

## 4. The four commonly discussed OOP principles

### 4.1 Encapsulation

Encapsulation groups data and the methods that operate on that data. It also supports controlling how an object's state is accessed or changed.

Python naming conventions:
- `name`: public attribute.
- `_name`: non-public implementation detail by convention; still accessible.
- `__name`: name-mangled attribute; this is not strict security or true private access control.

Use properties or methods when an attribute needs validation or controlled updates. Do not make every attribute private automatically; choose an interface that makes the class easier to use and maintain.

### 4.2 Inheritance

Inheritance lets a child class reuse and specialize behaviour from a parent class.

```python
class VirtualMachine(CloudResource):
    def __init__(self, name, subscription_id, resource_group,
                 location, tags, vm_size, os_type):
        super().__init__(
            name, subscription_id, resource_group, location, tags
        )
        self.vm_size = vm_size
        self.os_type = os_type
```

`VirtualMachine` inherits the common resource attributes and methods from `CloudResource`, then adds VM-specific state and behaviour.

`super()` delegates to the next class in the method resolution order (MRO). In simple single inheritance, this commonly means calling the parent implementation. It is preferable to hard-coding the parent class name when extending parent behaviour.

Use inheritance when the child genuinely **is a** kind of parent and can honour the parent's expected interface. Do not use inheritance only to avoid writing a few lines of code.

### 4.3 Polymorphism

Polymorphism means code can work with different object types through a common interface.

In the project, `CloudInventory.list_resources()` iterates over different resource objects and calls:

```python
res.display_details()
```

The inventory does not need separate display logic for each resource type because each object supports the same method (in this project, the child classes inherit it).

This is a practical example of polymorphic behaviour through a shared interface.

### 4.4 Abstraction

Abstraction exposes the essential operations while hiding implementation details. Python supports formal interfaces using the `abc` module and abstract base classes.

An abstract method defines an operation that concrete subclasses must implement. Do not confuse abstraction with simply hiding attributes: they solve related but different design problems.

The capstone used a common base class and shared methods, but did not require a formal `ABC` implementation.

## 5. Inheritance details and method overriding

A child class can define a method with the same name as a parent method. This is **method overriding**.

```python
class Base:
    def describe(self):
        print("Generic resource")

class Database(Base):
    def describe(self):
        print("Database resource")
```

Calling `describe()` on a `Database` instance uses the child implementation.

Use `super().method_name()` when the child should extend, rather than completely replace, the parent behaviour.

## 6. Composition

Composition models a **has-a** relationship: one object contains or manages other objects.

In the capstone:

```python
class CloudInventory:
    def __init__(self):
        self.resources = []

    def add_resource(self, resource):
        self.resources.append(resource)
```

A `CloudInventory` has a collection of cloud resource objects. It does not need to inherit from `CloudResource`.

Prefer composition when an object coordinates or contains other objects rather than being a specialized version of them.

## 7. Special (dunder) methods

Special methods have names surrounded by double underscores, for example `__init__`, `__str__`, `__repr__`, `__len__`, `__iter__`, and `__next__`.

Python invokes these methods through language operations and built-in functions.

Examples:
- `__init__`: initialize a newly created instance.
- `__str__`: user-friendly string representation, used by `str()` and usually `print()`.
- `__repr__`: developer-oriented representation; ideally unambiguous and useful for debugging.
- `__len__`: supports `len(obj)`.
- `__iter__`: returns an iterator.
- `__next__`: returns the next item or raises `StopIteration`.

Do not implement special methods merely for decoration. Add them when the object should naturally support the corresponding Python operation.

### `__str__` versus `__repr__`

- `__str__` is intended to be readable for users.
- `__repr__` is intended to be useful to developers when inspecting or debugging an object.
- If `__str__` is absent, Python may fall back to `__repr__`.

### Iterable versus iterator

- An **iterable** is an object from which an iterator can be obtained, typically with `iter(obj)`.
- An **iterator** produces values one at a time and implements `__next__`; an iterator's `__iter__` returns itself.
- A `for` loop obtains an iterator and repeatedly requests values until `StopIteration`.

A list is iterable, but it is not itself an iterator. `iter(my_list)` returns a list iterator.

## 8. Errors and exception handling

Exceptions communicate that an operation could not be completed as expected.

Useful built-in exceptions:
- `ValueError`: the value has the right general type but is invalid for the operation.
- `TypeError`: an operation or function received an inappropriate type.
- `KeyError`: a mapping key or requested item is missing.
- `AttributeError`: an object does not have the requested attribute.

In the inventory:
- `get_resource()` raises `KeyError` when a named resource does not exist.
- `remove_resource()` raises `ValueError` when no resource with the supplied name exists.

Raise an exception that communicates the actual failure. Avoid catching broad `Exception` unless you can handle the failure meaningfully; do not silently swallow errors.

## 9. Modules and packages

A **module** is a Python file that can contain classes, functions and variables. A **package** organizes related modules, commonly in a directory containing `__init__.py`.

The capstone separates responsibilities:

```text
cloud_resource_manager/
    models/
        __init__.py
        cloud_resource.py
        virtual_machine.py
        aks_cluster.py
        storage_account.py
    inventory/
        __init__.py
        cloud_inventory.py
    services/
        __init__.py
    utils/
        __init__.py
    main.py
```

Examples of imports used by the project:

```python
from models.virtual_machine import VirtualMachine
from inventory.cloud_inventory import CloudInventory
```

Run the program from the directory expected by these imports. Import behaviour depends on the current working directory and Python's module search path. For a larger installable application, use a consistent package entry point and package-aware imports.

Keep modules focused and avoid circular imports. Import only what a module actually uses.

## 10. Capstone architecture

### `CloudResource`
Stores common resource information:
- `name`
- `subscription_id`
- `resource_group`
- `location`
- `tags`
- `resource_id`
- `status`

It also provides `display_details()`.

### `VirtualMachine`
Inherits from `CloudResource` and adds:
- `vm_size`
- `os_type`
- `start()`
- `stop()`

The current methods simulate state changes by assigning `"running"` or `"stopped"`.

### `AKSCluster`
Inherits from `CloudResource` and adds:
- `kubernetes_version`
- `node_count`
- `node_pool_name`
- `vm_size`

### `StorageAccount`
Inherits from `CloudResource` and adds:
- `storage_account_type`
- `access_tier`
- `replication_type`
- `account_kind`

### `CloudInventory`
Manages a list of resource objects and provides operations to:
- Add and list resources.
- Count resources.
- Retrieve or remove a resource by name.
- Filter by environment and status.
- Count resources by concrete type.

The inventory uses composition. Its listing method relies on a shared method available on resource objects. Its type counter uses `isinstance()` to distinguish the three resource classes.

## 11. Important design decisions and limitations

1. **Simulated operations:** `start()` and `stop()` only update local Python state. Real cloud automation must call the provider API/SDK, handle authentication and failures, and update local state only after the provider confirms the operation.
2. **Resource identifiers:** `resource_id` starts as `None` because the simulated application does not receive an ID from Azure.
3. **Mutable tags:** Each resource should receive its own tags dictionary. Avoid using a shared mutable class attribute as a default.
4. **Duplicate names:** The current `add_resource()` allows duplicates. A production inventory should define whether names must be unique and validate accordingly.
5. **Type counting:** Explicit `isinstance()` checks are acceptable for the three resource types in this exercise. If the model grows, consider a deliberate extensible classification design.
6. **Status consistency:** In a real system, status is not authoritative merely because a local method changed a string. Provider state and asynchronous operations must be considered.
7. **Validation:** Validate inputs at boundaries where invalid data could cause failures or inconsistent state. Avoid adding validation everywhere without a clear requirement.

## 12. Common mistakes and corrections

| Mistake | Better approach |
|---|---|
| Confusing a class with an instance | Class is the blueprint; an instance is a created object. |
| Omitting `self` from an instance method | Include `self` as the first parameter. |
| Forgetting `super().__init__(...)` in a child initializer | Call it when the child needs the parent initialization. |
| Putting VM-only operations in the common base class | Keep behaviour on the class whose objects support that operation. |
| Using inheritance for a has-a relationship | Use composition, as `CloudInventory` does. |
| Returning only resource names from a filter when callers need objects | Return resource objects so callers can inspect and operate on them. |
| Removing an item while iterating without controlling the loop | Stop immediately after removal, or build a separate filtered collection. |
| Printing an object and expecting custom details automatically | Implement `__str__`/`__repr__`, or call a display method explicitly. |
| Assuming local status means Azure has changed state | Confirm the remote operation before updating authoritative state. |
| Using mutable class-level defaults | Create a fresh list/dictionary for each instance. |
| Catching every exception and ignoring it | Catch expected exceptions and handle or re-raise them meaningfully. |

## 13. Best practices checklist

- Give each class one clear responsibility.
- Keep common state and behaviour in a suitable base class.
- Keep specialized behaviour in the relevant child class.
- Prefer composition for coordinating or containing objects.
- Use clear names for classes, methods and variables.
- Keep methods focused and predictable.
- Validate inputs at meaningful boundaries.
- Raise specific exceptions with useful messages.
- Avoid unnecessary getters/setters and unnecessary private attributes.
- Avoid shared mutable class attributes unless sharing is intentional.
- Keep imports organized and avoid circular dependencies.
- Separate business logic from command-line/demo code.
- Test normal cases, boundary cases and failure cases.
- Distinguish simulated behaviour from real infrastructure operations.

## 14. Revision exercises

Try these without looking at the implementation first.

### Exercise 1 — Class and instance
Create two `StorageAccount` objects with different names and access tiers. Show that changing one object's access tier does not change the other.

### Exercise 2 — Inheritance
Explain which attributes a `VirtualMachine` receives from `CloudResource` and which attributes it defines itself.

### Exercise 3 — Polymorphism
Add a method that prints a short summary to each resource type, then call that method from one inventory loop without checking each type.

### Exercise 4 — Composition
Explain why `CloudInventory` contains a list of resources instead of inheriting from `CloudResource`.

### Exercise 5 — Exceptions
Test `get_resource()` with an unknown name. Catch only the expected exception and display a useful message.

### Exercise 6 — Special methods
Implement `__str__()` for `CloudResource`. Explain how `print(resource)` changes after the implementation.

### Exercise 7 — Iteration
Explain the difference between an iterable and an iterator. Demonstrate `iter()` and `next()` with a list.

### Exercise 8 — Design review
Decide how `add_resource()` should behave when a resource with the same name already exists. Implement and test the policy you choose.

### Exercise 9 — Testing
Write tests for adding, retrieving, removing, filtering and counting resources, including missing-resource and empty-inventory cases.

### Exercise 10 — Real-world boundary
Describe what must change before `VirtualMachine.start()` can safely start a real Azure VM. Consider authentication, API calls, failures, asynchronous completion and state reconciliation.

## 15. Quick self-assessment

You should be able to explain, in your own words:

- What a class and an object are.
- How `self` and `__init__` work.
- The difference between instance and class attributes.
- Encapsulation, inheritance, polymorphism and abstraction.
- Method overriding and `super()`.
- Composition versus inheritance.
- The purpose of common special methods.
- Iterable versus iterator.
- Why and when to raise exceptions.
- How modules and packages organize a Python application.
- How the capstone uses these concepts together.
- Why the capstone is a simulation rather than real Azure automation.

---

**Study recommendation:** Revisit these notes periodically and re-implement small parts of the capstone from memory. Understanding is strongest when you can explain the design choices and rebuild the behaviour without copying the original code.
