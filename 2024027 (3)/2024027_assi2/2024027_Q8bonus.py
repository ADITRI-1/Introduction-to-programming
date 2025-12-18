def convert_min(time_str):
    hours, minutes = map(int, time_str.split(':'))
    return hours * 60 + minutes

def convert_str(minutes):
    hours = minutes // 60
    mins = minutes % 60
    return f"{hours:02d}:{mins:02d}"

def process(schedule):
    slots = []
    for meeting in schedule:
        start, end = meeting.split('-')
        slots.append((convert_min(start), convert_min(end)))
    return free_slots(sorted(slots))

def free_slots(busy_slots, start_time=540, end_time=1020):
    available = []
    curr = start_time
    for start, end in busy_slots:
        if curr < start:
            available.append((curr, start))
        curr = max(curr, end)

    if curr < end_time:
        available.append((curr, end_time))

    return available

def slots_overlap(slot1, slot2):
    return not (slot1[1] <= slot2[0] or slot2[1] <= slot1[0])

def find_unique_slots(alice_slots, bob_slots, cameron_slots):
    
    def is_unique_slot(slot, other_slots1, other_slots2):
        for other_slot in other_slots1 + other_slots2:
            if slots_overlap(slot, other_slot):
                return False
        return True

    alice_unique = []
    bob_unique = []
    cameron_unique = []

    for slot in alice_slots:
        if is_unique_slot(slot, bob_slots, cameron_slots):
            alice_unique.append(slot)

    for slot in bob_slots:
        if is_unique_slot(slot, alice_slots, cameron_slots):
            bob_unique.append(slot)

    for slot in cameron_slots:
        if is_unique_slot(slot, alice_slots, bob_slots):
            cameron_unique.append(slot)

    return alice_unique, bob_unique, cameron_unique

def find_shared_slots(slots1, slots2):
    shared = []
    for s1 in slots1:
        for s2 in slots2:
            if slots_overlap(s1, s2):
                start = max(s1[0], s2[0])
                end = min(s1[1], s2[1])
                if end - start >= 30: 
                    shared.append((start, end))
    return shared

def possible_slots(alice_schedule, bob_schedule, cameron_schedule):
    alice_slots = process(alice_schedule)
    bob_slots = process(bob_schedule)
    cameron_slots = process(cameron_schedule)

    alice_unique, bob_unique, cameron_unique = find_unique_slots(alice_slots, bob_slots, cameron_slots)

    result = []
    
    def format_slots(slots):
        return [f"{convert_str(s[0])}-{convert_str(s[1])}" for s in slots]

    conflicts = []
    
    ab_shared = find_shared_slots(alice_slots, bob_slots)
    if ab_shared and not (alice_unique or bob_unique):
        conflicts.append(("Alice", "Bob", format_slots(ab_shared)))

    ac_shared = find_shared_slots(alice_slots, cameron_slots)
    if ac_shared and not (alice_unique or cameron_unique):
        conflicts.append(("Alice", "Cameron", format_slots(ac_shared)))

    bc_shared = find_shared_slots(bob_slots, cameron_slots)
    if bc_shared and not (bob_unique or cameron_unique):
        conflicts.append(("Bob", "Cameron", format_slots(bc_shared)))

    result = []
    
    if alice_unique:
        result.append(f"Alice's unique slots: {', '.join(format_slots(alice_unique))}")
    elif len(alice_slots) > 0:
        result.append("Alice has slots but they overlap with others")
    else:
        result.append("Sorry, Alice is not free today")

    if bob_unique:
        result.append(f"Bob's unique slots: {', '.join(format_slots(bob_unique))}")
    elif len(bob_slots) > 0:
        result.append("Bob has slots but they overlap with others")
    else:
        result.append("Sorry, Bob is not free today")

    if cameron_unique:
        result.append(f"Cameron's unique slots: {', '.join(format_slots(cameron_unique))}")
    elif len(cameron_slots) > 0:
        result.append("Cameron has slots but they overlap with others")
    else:
        result.append("Sorry, Cameron is not free today")

    if conflicts:
        result.append("\nConflicts found:")
        for p1, p2, shared_slots in conflicts:
            result.append(f"{p1} and {p2} share only these slots: {', '.join(shared_slots)}")

    return "\n".join(result)

def _test():
    print("\nTest Case 1: Unique slots available")
    test1_alice = ["12:00-13:00"]
    test1_bob = ["14:00-15:00"]
    test1_cameron = ["16:00-17:00"]
    result1 = possible_slots(test1_alice, test1_bob, test1_cameron)
    print(result1)

    print("\nTest Case 2: Conflicts present")
    test2_alice = ["09:00-12:00"]
    test2_bob = ["09:00-12:00"]
    test2_cameron = ["12:00-17:00"]
    result2 = possible_slots(test2_alice, test2_bob, test2_cameron)
    print(result2)

    print("\nTest Case 3: Mixed availability")
    test3_alice = ["09:00-12:00"]
    test3_bob = ["12:00-15:00"]
    test3_cameron = ["15:00-17:00"]
    result3 = possible_slots(test3_alice, test3_bob, test3_cameron)
    print(result3)

_test()
print("\nExample Case:")
alice_schedule = ["15:00-16:00", "12:00-13:15"]
bob_schedule = ["14:00-14:30", "12:30-13:30"]
cameron_schedule = ["09:00-10:00", "15:30-16:30"]
    
result = possible_slots(alice_schedule, bob_schedule, cameron_schedule)
print(result)
