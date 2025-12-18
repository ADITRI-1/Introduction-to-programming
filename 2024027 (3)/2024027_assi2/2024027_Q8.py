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

def possible_slots(alice_schedule, bob_schedule, cameron_schedule):
    alice_slots = process(alice_schedule)
    bob_slots = process(bob_schedule)
    cameron_slots = process(cameron_schedule)

    common_slots = []
    for a_slot in alice_slots:
        for b_slot in bob_slots:
            for c_slot in cameron_slots:
                start = max(a_slot[0], b_slot[0], c_slot[0])
                end = min(a_slot[1], b_slot[1], c_slot[1])
                if start + 30 <= end:
                    curr = start
                    while curr + 30 <= end:
                        common_slots.append((curr, curr + 30))
                        curr += 30

    if common_slots:
        formatted_slots = [(convert_str(start), convert_str(end)) for start, end in common_slots]
        
        return f"Common slots available for all participants:\n" + \
            "\n".join([f"- {slot[0]}-{slot[1]}" for slot in formatted_slots])

    conflicts = []

    for a_slot in alice_slots:
        for b_slot in bob_slots:
            start = max(a_slot[0], b_slot[0])
            end = min(a_slot[1], b_slot[1])
            if start + 30 <= end:
                curr = start
                while curr + 30 <= end:
                    conflicts.append(("Alice", "Bob", "Cameron", 
                                   (convert_str(curr), 
                                    convert_str(curr + 30))))
                    curr += 30

    for a_slot in alice_slots:
        for c_slot in cameron_slots:
            start = max(a_slot[0], c_slot[0])
            end = min(a_slot[1], c_slot[1])
            if start + 30 <= end:
                curr = start
                while curr + 30 <= end:
                    conflicts.append(("Alice", "Cameron", "Bob", 
                                   (convert_str(curr), 
                                    convert_str(curr + 30))))
                    curr += 30

    for b_slot in bob_slots:
        for c_slot in cameron_slots:
            start = max(b_slot[0], c_slot[0])
            end = min(b_slot[1], c_slot[1])
            if start + 30 <= end:
                curr = start
                while curr + 30 <= end:
                    conflicts.append(("Bob", "Cameron", "Alice", 
                                   (convert_str(curr), 
                                    convert_str(curr + 30))))
                    curr += 30

    if conflicts:
        conflict_msg = "Conflicts found:\n"
        curr_pair = None
        curr_slots = []
        
        for p1, p2, unavailable, time_slot in conflicts:
            if (p1, p2) != curr_pair:
                if curr_pair:
                    conflict_msg += f"- {curr_pair[0]} and {curr_pair[1]} can meet at:\n"
                    conflict_msg += "  " + ", ".join([f"{slot[0]}-{slot[1]}" for slot in curr_slots])
                    conflict_msg += f"\n  (but {unavailable} is not available)\n"
                curr_pair = (p1, p2)
                curr_slots = [time_slot]
            else:
                curr_slots.append(time_slot)
        
        if curr_pair:
            conflict_msg += f"- {curr_pair[0]} and {curr_pair[1]} can meet at:\n"
            conflict_msg += "  " + ", ".join([f"{slot[0]}-{slot[1]}" for slot in curr_slots])
            conflict_msg += f"\n  (but {unavailable} is not available)"
        
        return conflict_msg

    return "No common slots or viable conflicts found"

def _test():
    
    print("\nTest Case 1: Common slots available")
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

    print("\nTest Case 3: No common slots")
    test3_alice = ["09:00-12:00"]
    test3_bob = ["12:00-15:00"]
    test3_cameron = ["15:00-17:00"]
    result3 = possible_slots(test3_alice, test3_bob, test3_cameron)
    print(result3)

_test()

alice_schedule =["9:00-11:00", "12:00-13:15"]
bob_schedule = ["9:30-12:00", "12:30-17:00"]
cameron_schedule = ["10:00-12:00", "15:30-16:30"]

result = possible_slots(alice_schedule, bob_schedule, cameron_schedule)
print(result)
