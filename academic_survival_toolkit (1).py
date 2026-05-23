# ============================================================
#  ACADEMIC SURVIVAL TOOLKIT
#  Honors Python I - Final Project
#  Student: [Your Name Here]
#  Date: May 2026
#  Description: A command-line toolkit to help students manage
#               assignments, track grades, and stay on top of
#               their academic life. Built in VS Code.
# ============================================================

# Quick note from me: I started this project wanting to do
# something simple but it kind of grew into a lot more than
# I expected. There were definitely some frustrating moments
# (especially with the parallel lists and getting the
# formatting to line up right) but I'm pretty happy with how
# it turned out. I tested basically everything in VS Code
# using the terminal and fixed a LOT of bugs along the way.

import random
import time
import datetime

# ============================================================
#  GLOBAL DATA STORAGE
#  Using parallel lists to track assignments and grades.
#  I know it's not the most elegant solution but it works
#  and it made sense to me while I was building it.
# ============================================================

# Assignment tracker lists (all parallel - same index = same assignment)
assignment_names   = []
assignment_subjects = []
assignment_due_dates = []
assignment_priorities = []   # "High", "Medium", "Low"
assignment_done    = []      # True or False

# Grade tracker lists (parallel too)
grade_subjects  = []
grade_names     = []
grade_scores    = []
grade_maxes     = []

# Productivity / session stuff
study_streak    = 0
session_start   = datetime.datetime.now()

# Motivational quotes - I picked these myself
MOTIVATIONAL_QUOTES = [
    "You don't have to be perfect. You just have to keep going.",
    "One assignment at a time. That's all.",
    "Future you is counting on present you. Don't let them down.",
    "Even slow progress is still progress.",
    "Tired? Rest. Don't quit.",
    "Every A started as an attempt.",
    "You've survived 100% of your bad school days so far.",
    "Small steps every day beat one giant effort once.",
    "The work you do right now is planting seeds.",
    "It's okay to not know yet. That's literally what learning is.",
]

STUDY_TIPS = [
    "Try the Pomodoro technique: 25 minutes on, 5 minutes off.",
    "Write notes by hand when you can. It helps you remember better.",
    "Before you study, drink some water. Seriously.",
    "Start with the subject you like least. Get it out of the way.",
    "Read your notes out loud. It feels weird but it works.",
    "Quiz yourself instead of just re-reading.",
    "If you're stuck, take a 10 minute walk and come back.",
    "Break your assignment into the smallest steps possible.",
    "Study at the same time each day if you can. Build the habit.",
    "Don't multitask. Phone down, one thing at a time.",
]

# GPA conversion scale (standard 4.0)
GRADE_SCALE = [
    (93, 4.0, "A"),
    (90, 3.7, "A-"),
    (87, 3.3, "B+"),
    (83, 3.0, "B"),
    (80, 2.7, "B-"),
    (77, 2.3, "C+"),
    (73, 2.0, "C"),
    (70, 1.7, "C-"),
    (67, 1.3, "D+"),
    (63, 1.0, "D"),
    (60, 0.7, "D-"),
    (0,  0.0, "F"),
]


# ============================================================
#  UTILITY / HELPER FUNCTIONS
# ============================================================

def print_divider(char="=", length=55):
    """Prints a divider line. I used this everywhere because
    it made the terminal output look way cleaner."""
    print(char * length)


def print_header(title):
    """Prints a formatted section header with dividers."""
    print()
    print_divider()
    print(f"  {title}")
    print_divider()


def press_enter():
    """Simple pause so the user can read output before the
    menu shows up again. I added this after testing because
    things were flying by too fast."""
    print()
    input("  [Press Enter to continue...]")


def get_valid_int(prompt, low, high):
    """Keeps asking for a number until the user gives a valid
    integer inside the given range. Took me a while to get
    the error handling right on this one.

    Args:
        prompt (str): The message shown to the user.
        low (int): Minimum allowed value.
        high (int): Maximum allowed value.

    Returns:
        int: A valid integer from the user.
    """
    while True:
        try:
            value = int(input(prompt))
            if low <= value <= high:
                return value
            else:
                print(f"  ** Please enter a number between {low} and {high}.")
        except ValueError:
            print("  ** That's not a number. Try again.")


def get_valid_float(prompt, low=0.0, high=100.0):
    """Same idea as get_valid_int but for floats. Used for
    entering scores and grades.

    Args:
        prompt (str): The message shown to the user.
        low (float): Minimum allowed value.
        high (float): Maximum allowed value.

    Returns:
        float: A valid float from the user.
    """
    while True:
        try:
            value = float(input(prompt))
            if low <= value <= high:
                return value
            else:
                print(f"  ** Please enter a number between {low} and {high}.")
        except ValueError:
            print("  ** That's not a valid number. Try again.")


def score_to_letter(percent):
    """Converts a percentage to a letter grade and GPA points
    using the grade scale list at the top.

    Args:
        percent (float): The percentage (0-100).

    Returns:
        tuple: (gpa_points, letter_grade)
    """
    for cutoff, gpa, letter in GRADE_SCALE:
        if percent >= cutoff:
            return gpa, letter
    return 0.0, "F"


# ============================================================
#  PASSWORD SYSTEM
# ============================================================

def setup_password():
    """Lets the user create a new password. The password has
    to be alphanumeric (letters AND numbers both) and at least
    6 characters. This loop gave me some trouble figuring out
    how to check both conditions at once.

    Returns:
        str: The password the user created.
    """
    print_header("CREATE YOUR ACCOUNT PASSWORD")
    print("  Your password must:")
    print("   - Be at least 6 characters")
    print("   - Contain both letters AND numbers")
    print()

    while True:
        pwd = input("  Create password: ").strip()

        has_letter = False
        has_digit  = False

        for ch in pwd:
            if ch.isalpha():
                has_letter = True
            if ch.isdigit():
                has_digit = True

        if len(pwd) < 6:
            print("  ** Too short. At least 6 characters please.")
        elif not has_letter or not has_digit:
            print("  ** Must include both letters and numbers.")
        else:
            confirm = input("  Confirm password: ").strip()
            if confirm == pwd:
                print("\n  Password created!")
                time.sleep(0.8)
                return pwd
            else:
                print("  ** Passwords don't match. Try again.")


def login(stored_password):
    """Handles the login screen. Gives the user 3 attempts
    before locking them out.

    Args:
        stored_password (str): The password set during setup.

    Returns:
        bool: True if login succeeded, False if not.
    """
    print_header("LOGIN")
    attempts = 3

    while attempts > 0:
        pwd = input("  Enter your password: ").strip()
        if pwd == stored_password:
            print("\n  Login successful!")
            time.sleep(0.7)
            return True
        else:
            attempts -= 1
            if attempts > 0:
                print(f"  ** Wrong password. {attempts} attempt(s) left.")
            else:
                print("  ** Too many failed attempts. Exiting.")
                return False

    return False


# ============================================================
#  ASCII ART TITLE
# ============================================================

def print_title():
    """Prints the ASCII art title screen. I made this after
    everything else was done as a finishing touch."""
    print("\n")
    print("  ╔═══════════════════════════════════════════════════╗")
    print("  ║       ACADEMIC  SURVIVAL  TOOLKIT                 ║")
    print("  ║       Honors Python I  |  Final Project           ║")
    print("  ╚═══════════════════════════════════════════════════╝")
    print()
    print("     Your grades. Your assignments. Under control.")
    print()


# ============================================================
#  ASSIGNMENT TRACKER
# ============================================================

def add_assignment():
    """Adds a new assignment to the parallel lists. Asks for
    name, subject, due date, and priority level.
    """
    print_header("ADD ASSIGNMENT")

    name = input("  Assignment name: ").strip()
    if name == "":
        print("  ** Name can't be blank.")
        return

    subject = input("  Subject: ").strip()
    if subject == "":
        print("  ** Subject can't be blank.")
        return

    due = input("  Due date (e.g. May 30): ").strip()
    if due == "":
        due = "No date given"

    print("  Priority: 1=High  2=Medium  3=Low")
    pri_choice = get_valid_int("  Choose priority (1-3): ", 1, 3)
    priority_map = {1: "High", 2: "Medium", 3: "Low"}
    priority = priority_map[pri_choice]

    assignment_names.append(name)
    assignment_subjects.append(subject)
    assignment_due_dates.append(due)
    assignment_priorities.append(priority)
    assignment_done.append(False)

    print(f"\n  Assignment '{name}' added!")
    time.sleep(0.5)


def view_assignments():
    """Displays all assignments in a formatted table. Shows
    status (Done or Pending), priority, subject, and due date.
    Getting this to line up nicely was honestly one of the
    harder parts of this whole project."""
    print_header("ALL ASSIGNMENTS")

    if len(assignment_names) == 0:
        print("  No assignments yet. Add some first!")
        press_enter()
        return

    print(f"  {'#':<4} {'NAME':<22} {'SUBJECT':<14} {'DUE':<12} {'PRIORITY':<10} {'STATUS'}")
    print_divider("-", 55)

    for i in range(len(assignment_names)):
        status = "Done  ✓" if assignment_done[i] else "Pending"
        name_display = assignment_names[i]
        if len(name_display) > 20:
            name_display = name_display[:19] + "."

        print(f"  {i+1:<4} {name_display:<22} {assignment_subjects[i]:<14} "
              f"{assignment_due_dates[i]:<12} {assignment_priorities[i]:<10} {status}")

    print()
    pending = assignment_done.count(False)
    done    = assignment_done.count(True)
    print(f"  Total: {len(assignment_names)}  |  Pending: {pending}  |  Completed: {done}")
    press_enter()


def mark_assignment_done():
    """Lets the user mark an assignment as complete."""
    print_header("MARK ASSIGNMENT COMPLETE")

    if len(assignment_names) == 0:
        print("  No assignments to mark.")
        press_enter()
        return

    for i in range(len(assignment_names)):
        status = "[Done]" if assignment_done[i] else "[Pending]"
        print(f"  {i+1}. {assignment_names[i]} - {assignment_subjects[i]} {status}")

    print()
    choice = get_valid_int("  Enter assignment number to mark done (0 to cancel): ",
                            0, len(assignment_names))
    if choice == 0:
        return

    idx = choice - 1
    if assignment_done[idx]:
        print("  ** Already marked as done.")
    else:
        assignment_done[idx] = True
        global study_streak
        study_streak += 1
        print(f"\n  '{assignment_names[idx]}' marked complete!")
        print(f"  Completion streak: {study_streak} assignments!")
    press_enter()


def remove_assignment():
    """Removes an assignment from all parallel lists using pop().
    Had a bug here for a while where I forgot to remove from
    every list and things got out of sync."""
    print_header("REMOVE ASSIGNMENT")

    if len(assignment_names) == 0:
        print("  No assignments to remove.")
        press_enter()
        return

    for i in range(len(assignment_names)):
        print(f"  {i+1}. {assignment_names[i]} - {assignment_subjects[i]}")

    print()
    choice = get_valid_int("  Enter number to remove (0 to cancel): ",
                            0, len(assignment_names))
    if choice == 0:
        return

    idx = choice - 1
    removed_name = assignment_names[idx]

    assignment_names.pop(idx)
    assignment_subjects.pop(idx)
    assignment_due_dates.pop(idx)
    assignment_priorities.pop(idx)
    assignment_done.pop(idx)

    print(f"\n  '{removed_name}' removed.")
    press_enter()


def search_assignments():
    """Searches through assignment names and subjects for a
    keyword using the 'in' keyword. Shows all matches."""
    print_header("SEARCH ASSIGNMENTS")

    if len(assignment_names) == 0:
        print("  No assignments to search.")
        press_enter()
        return

    keyword = input("  Search for: ").strip().lower()
    if keyword == "":
        print("  ** Search term can't be blank.")
        press_enter()
        return

    found = False
    print()
    for i in range(len(assignment_names)):
        if keyword in assignment_names[i].lower() or keyword in assignment_subjects[i].lower():
            status = "Done" if assignment_done[i] else "Pending"
            print(f"  [{i+1}] {assignment_names[i]} | {assignment_subjects[i]} "
                  f"| Due: {assignment_due_dates[i]} | {status}")
            found = True

    if not found:
        print(f"  No assignments found matching '{keyword}'.")

    press_enter()


def check_overdue():
    """Scans assignments for anything with 'overdue' in the
    due date field, OR assignments that are still pending.
    This is a simplified version - I originally tried to do
    real date math but it got complicated fast."""
    print_header("OVERDUE / URGENT ASSIGNMENTS")

    if len(assignment_names) == 0:
        print("  No assignments yet.")
        press_enter()
        return

    # Flag high priority pending items
    urgent_found = False
    for i in range(len(assignment_names)):
        if not assignment_done[i] and assignment_priorities[i] == "High":
            print(f"  ⚠ HIGH PRIORITY: {assignment_names[i]} ({assignment_subjects[i]}) - Due: {assignment_due_dates[i]}")
            urgent_found = True

    if not urgent_found:
        print("  No high-priority pending assignments. Nice work!")

    press_enter()


# ============================================================
#  GRADE TRACKER
# ============================================================

def add_grade():
    """Adds a grade entry. Asks for subject, assignment name,
    score, and max possible score."""
    print_header("ADD GRADE")

    subject = input("  Subject: ").strip()
    if subject == "":
        print("  ** Subject can't be blank.")
        return

    name = input("  Assignment/test name: ").strip()
    if name == "":
        name = "Untitled"

    score  = get_valid_float("  Your score: ", 0, 9999)
    max_sc = get_valid_float("  Max possible score: ", 1, 9999)

    if score > max_sc:
        print("  ** Score can't be higher than max. Setting score to max.")
        score = max_sc

    grade_subjects.append(subject)
    grade_names.append(name)
    grade_scores.append(score)
    grade_maxes.append(max_sc)

    percent = (score / max_sc) * 100
    _, letter = score_to_letter(percent)
    print(f"\n  Grade added! {score}/{max_sc} = {percent:.1f}% ({letter})")
    time.sleep(0.6)


def view_grades():
    """Displays all grade entries with percentages and letter
    grades. Also shows subject averages at the bottom."""
    print_header("GRADE BOOK")

    if len(grade_subjects) == 0:
        print("  No grades recorded yet.")
        press_enter()
        return

    print(f"  {'#':<4} {'SUBJECT':<16} {'ASSIGNMENT':<20} {'SCORE':<14} {'%':<8} {'GRADE'}")
    print_divider("-", 55)

    for i in range(len(grade_subjects)):
        percent = (grade_scores[i] / grade_maxes[i]) * 100
        _, letter = score_to_letter(percent)
        score_display = f"{grade_scores[i]}/{grade_maxes[i]}"
        assign_display = grade_names[i]
        if len(assign_display) > 18:
            assign_display = assign_display[:17] + "."

        print(f"  {i+1:<4} {grade_subjects[i]:<16} {assign_display:<20} "
              f"{score_display:<14} {percent:<8.1f} {letter}")

    # Subject averages
    print()
    print("  --- Subject Averages ---")
    seen_subjects = []
    for subj in grade_subjects:
        if subj not in seen_subjects:
            seen_subjects.append(subj)

    for subj in seen_subjects:
        total_score = 0
        total_max   = 0
        for i in range(len(grade_subjects)):
            if grade_subjects[i] == subj:
                total_score += grade_scores[i]
                total_max   += grade_maxes[i]
        avg = (total_score / total_max) * 100
        _, letter = score_to_letter(avg)
        print(f"  {subj}: {avg:.1f}% ({letter})")

    press_enter()


def calculate_average():
    """Calculates the overall GPA estimate and average across
    all entered grades."""
    print_header("GRADE AVERAGE CALCULATOR")

    if len(grade_scores) == 0:
        print("  No grades to calculate. Add some grades first!")
        press_enter()
        return

    total_score = sum(grade_scores)
    total_max   = sum(grade_maxes)
    overall_pct = (total_score / total_max) * 100
    gpa_pts, letter = score_to_letter(overall_pct)

    print(f"  Overall Average : {overall_pct:.2f}%")
    print(f"  Letter Grade    : {letter}")
    print(f"  GPA Points      : {gpa_pts:.1f}")

    # Simple progress bar
    filled  = int(overall_pct / 5)  # each block = 5%
    empty   = 20 - filled
    bar     = "█" * filled + "░" * empty
    print(f"\n  [{bar}] {overall_pct:.1f}%")

    press_enter()


def estimate_gpa():
    """Estimates overall GPA from all recorded grades and
    shows a breakdown by subject."""
    print_header("GPA ESTIMATOR")

    if len(grade_subjects) == 0:
        print("  No grades recorded. Add grades first.")
        press_enter()
        return

    seen_subjects = []
    for subj in grade_subjects:
        if subj not in seen_subjects:
            seen_subjects.append(subj)

    subject_gpas = []
    print(f"  {'SUBJECT':<20} {'AVG %':<10} {'LETTER':<8} {'GPA'}")
    print_divider("-", 45)

    for subj in seen_subjects:
        total_score = 0
        total_max   = 0
        for i in range(len(grade_subjects)):
            if grade_subjects[i] == subj:
                total_score += grade_scores[i]
                total_max   += grade_maxes[i]
        avg = (total_score / total_max) * 100
        gpa_pts, letter = score_to_letter(avg)
        subject_gpas.append(gpa_pts)
        print(f"  {subj:<20} {avg:<10.1f} {letter:<8} {gpa_pts:.1f}")

    if subject_gpas:
        estimated_gpa = sum(subject_gpas) / len(subject_gpas)
        print()
        print(f"  Estimated GPA: {estimated_gpa:.2f} / 4.00")

    press_enter()


# ============================================================
#  PRODUCTIVITY AND MOTIVATION
# ============================================================

def show_productivity():
    """Shows a productivity dashboard: assignments done,
    completion rate, study streak, and session time."""
    print_header("PRODUCTIVITY DASHBOARD")

    total       = len(assignment_names)
    done_count  = assignment_done.count(True)
    pending     = assignment_done.count(False)

    if total > 0:
        rate = (done_count / total) * 100
    else:
        rate = 0.0

    # How long we've been running this session
    now      = datetime.datetime.now()
    elapsed  = now - session_start
    minutes  = int(elapsed.total_seconds() / 60)
    seconds  = int(elapsed.total_seconds() % 60)

    # Productivity score (kind of made this up but it feels right)
    score = int(rate * 0.6 + min(study_streak * 5, 40))

    print(f"  Total Assignments  : {total}")
    print(f"  Completed          : {done_count}")
    print(f"  Pending            : {pending}")
    print(f"  Completion Rate    : {rate:.1f}%")
    print(f"  Completion Streak  : {study_streak} assignment(s)")
    print(f"  Session Time       : {minutes}m {seconds}s")
    print()

    # Progress bar for completion rate
    filled = int(rate / 5)
    empty  = 20 - filled
    bar    = "█" * filled + "░" * empty
    print(f"  Completion  [{bar}] {rate:.0f}%")

    # Productivity score bar
    score_fill  = min(int(score / 5), 20)
    score_empty = 20 - score_fill
    score_bar   = "█" * score_fill + "░" * score_empty
    print(f"  Productivity[{score_bar}] {score}/100")

    press_enter()


def get_motivational_quote():
    """Displays a random motivational quote and a random
    study tip. I pick the quotes from a list I made."""
    print_header("MOTIVATION + STUDY TIP")

    quote = random.choice(MOTIVATIONAL_QUOTES)
    tip   = random.choice(STUDY_TIPS)

    print(f'  "{quote}"')
    print()
    print(f"  Study Tip: {tip}")

    press_enter()


def study_timer():
    """A simple simulated study timer. The user enters how
    many minutes they want to 'study' and the program counts
    down (simulated, not real time). I wanted to do real
    sleep() but that felt annoying for testing."""
    print_header("STUDY TIMER (SIMULATED)")

    minutes = get_valid_int("  How many minutes do you want to study? (1-120): ", 1, 120)

    print(f"\n  Starting {minutes}-minute study session...")
    print("  (Simulating timer - not real time)")
    print()

    # Simulate countdown in steps
    steps = [minutes, int(minutes * 0.75), int(minutes * 0.5), int(minutes * 0.25), 0]
    for remaining in steps:
        time.sleep(0.4)
        fill  = int((minutes - remaining) / minutes * 20)
        empty = 20 - fill
        bar   = "█" * fill + "░" * empty
        print(f"  [{bar}] {remaining} min remaining    ", end="\r")

    print()
    print("\n  Session complete! Great work.")
    global study_streak
    study_streak += 1
    print(f"  Streak is now: {study_streak}")
    press_enter()


# ============================================================
#  STUDENT REPORT
# ============================================================

def generate_report():
    """Generates a full student status report: assignments,
    grades, GPA, and productivity. Kind of the highlight
    feature of the whole thing."""
    print_header("STUDENT ACADEMIC REPORT")

    today = datetime.datetime.now()
    print(f"  Generated: {today.strftime('%B %d, %Y at %I:%M %p')}")
    print()

    # Assignments summary
    total   = len(assignment_names)
    done_ct = assignment_done.count(True)
    pending = total - done_ct
    rate    = (done_ct / total * 100) if total > 0 else 0

    print("  ASSIGNMENTS")
    print_divider("-", 40)
    print(f"  Total Assigned : {total}")
    print(f"  Completed      : {done_ct}")
    print(f"  Pending        : {pending}")
    print(f"  Completion Rate: {rate:.1f}%")
    print()

    # High priority pending
    urgent = []
    for i in range(len(assignment_names)):
        if not assignment_done[i] and assignment_priorities[i] == "High":
            urgent.append(assignment_names[i])

    if urgent:
        print("  HIGH PRIORITY PENDING:")
        for u in urgent:
            print(f"   ⚠  {u}")
    else:
        print("  No high-priority items pending.")

    print()

    # Grade summary
    print("  GRADES")
    print_divider("-", 40)
    if len(grade_scores) == 0:
        print("  No grades recorded.")
    else:
        total_score = sum(grade_scores)
        total_max   = sum(grade_maxes)
        overall_pct = (total_score / total_max) * 100
        gpa_pts, letter = score_to_letter(overall_pct)
        print(f"  Grades Entered : {len(grade_scores)}")
        print(f"  Overall Average: {overall_pct:.2f}%")
        print(f"  Letter Grade   : {letter}")
        print(f"  Est. GPA       : {gpa_pts:.1f} / 4.0")

    print()

    # Productivity
    score = int(rate * 0.6 + min(study_streak * 5, 40))
    print("  PRODUCTIVITY")
    print_divider("-", 40)
    print(f"  Completion Streak: {study_streak}")
    print(f"  Productivity Score: {score}/100")

    press_enter()


# ============================================================
#  SUBJECT ANALYTICS
# ============================================================

def subject_analytics():
    """Breaks down assignments by subject so you can see
    which subjects are taking the most work."""
    print_header("SUBJECT ANALYTICS")

    if len(assignment_names) == 0 and len(grade_subjects) == 0:
        print("  No data yet. Add some assignments or grades first!")
        press_enter()
        return

    # Collect all subjects mentioned
    all_subjects = []
    for s in assignment_subjects:
        if s not in all_subjects:
            all_subjects.append(s)
    for s in grade_subjects:
        if s not in all_subjects:
            all_subjects.append(s)

    print(f"  {'SUBJECT':<18} {'ASSIGNMENTS':<14} {'COMPLETED':<12} {'GRADES':<8} {'AVG%'}")
    print_divider("-", 55)

    for subj in all_subjects:
        assign_count = 0
        done_count   = 0
        for i in range(len(assignment_subjects)):
            if assignment_subjects[i] == subj:
                assign_count += 1
                if assignment_done[i]:
                    done_count += 1

        grade_count  = 0
        subj_total   = 0
        subj_max     = 0
        for i in range(len(grade_subjects)):
            if grade_subjects[i] == subj:
                grade_count += 1
                subj_total  += grade_scores[i]
                subj_max    += grade_maxes[i]

        avg_display = f"{(subj_total/subj_max*100):.1f}%" if subj_max > 0 else "N/A"

        print(f"  {subj:<18} {assign_count:<14} {done_count:<12} {grade_count:<8} {avg_display}")

    press_enter()


# ============================================================
#  MENUS
# ============================================================

def assignment_menu():
    """Sub-menu for all assignment-related features."""
    while True:
        print_header("ASSIGNMENT TRACKER")
        print("  1. Add Assignment")
        print("  2. View All Assignments")
        print("  3. Mark Assignment Complete")
        print("  4. Remove Assignment")
        print("  5. Search Assignments")
        print("  6. View High Priority / Urgent")
        print("  0. Back to Main Menu")
        print()

        choice = get_valid_int("  Choose (0-6): ", 0, 6)

        if choice == 1:
            add_assignment()
        elif choice == 2:
            view_assignments()
        elif choice == 3:
            mark_assignment_done()
        elif choice == 4:
            remove_assignment()
        elif choice == 5:
            search_assignments()
        elif choice == 6:
            check_overdue()
        elif choice == 0:
            break


def grade_menu():
    """Sub-menu for all grade-related features."""
    while True:
        print_header("GRADE TRACKER")
        print("  1. Add Grade")
        print("  2. View Grade Book")
        print("  3. Calculate Overall Average")
        print("  4. Estimate GPA")
        print("  0. Back to Main Menu")
        print()

        choice = get_valid_int("  Choose (0-4): ", 0, 4)

        if choice == 1:
            add_grade()
        elif choice == 2:
            view_grades()
        elif choice == 3:
            calculate_average()
        elif choice == 4:
            estimate_gpa()
        elif choice == 0:
            break


def main_menu():
    """The main menu. Shows all top-level options and routes
    to sub-menus or feature functions."""
    while True:
        print_title()
        print("  MAIN MENU")
        print_divider("-", 40)
        print("  1. Assignment Tracker")
        print("  2. Grade Tracker")
        print("  3. Productivity Dashboard")
        print("  4. Study Timer")
        print("  5. Student Report")
        print("  6. Subject Analytics")
        print("  7. Motivation + Study Tip")
        print("  8. Exit")
        print()

        choice = get_valid_int("  Choose (1-8): ", 1, 8)

        if choice == 1:
            assignment_menu()
        elif choice == 2:
            grade_menu()
        elif choice == 3:
            show_productivity()
        elif choice == 4:
            study_timer()
        elif choice == 5:
            generate_report()
        elif choice == 6:
            subject_analytics()
        elif choice == 7:
            get_motivational_quote()
        elif choice == 8:
            print()
            print("  Thanks for using the Academic Survival Toolkit!")
            print("  Good luck with your classes. You've got this.")
            print()
            break


# ============================================================
#  MAIN ENTRY POINT
# ============================================================

def main():
    """Main function - handles startup, password setup, and
    launches the main menu."""
    print_title()
    print("  Welcome to the Academic Survival Toolkit!")
    print()
    print("  1. Create a new account")
    print("  2. Log into existing account")
    print()

    try:
        startup_choice = get_valid_int("  Choose (1 or 2): ", 1, 2)
    except KeyboardInterrupt:
        print("\n\n  Goodbye!\n")
        return

    if startup_choice == 1:
        password = setup_password()
    else:
        # For demo/testing: default password is "demo123"
        print("  (Demo mode: default password is  demo123 )")
        password = "demo123"

    if not login(password):
        return

    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\n  Interrupted. Goodbye!\n")


# Run it!
if __name__ == "__main__":
    main()
