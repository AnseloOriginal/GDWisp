from typing import TypeGuard
from src.operations.git.diff.logic.events_scope.events.foreach import foreach_diff
from src.operations.git.diff.logic.events_scope.events.foreach_child_variable import foreach_child_variable_diff
from src.operations.git.diff.logic.events_scope.events.repeat import repeat_diff
from src.operations.git.diff.logic.events_scope.events.while_event import while_diff
from src.operations.git.diff.logic.events_scope.events.event_else import else_event_diff
from src.operations.git.diff.logic.events_scope.events.standard_diff import standard_diff
from src.operations.git.diff.logic.events_scope.events.comment import diff_comment
from src.operations.git.diff.types import BaseEventDiff, EventDiff, EventStore, SingularEventDiff, SpecificEventDiff, StandardEventDiff
from src.operations.git.diff.logic.events_scope.score import similarity_score
from src.operations.project.types import EventData
import src.utils.typing as check

unsupported_events = [
    "BuiltinCommonInstructions::JsCode",
    "BuiltinCommonInstructions::Group",
    "BuiltinCommonInstructions::Link"
]
def diff_events(events: list[EventData], old: list[EventData] | None):
    print("-----Testing Events----")
    e: EventStore = []
    at_least_one_diff = False #This ignores undiffed events (similar)
    shadow_clone = old.copy() if old else []
    for event_location, event in enumerate(events):
        if event["type"] in unsupported_events:
            print(f"Found an unsupported event {event["type"]}")
            continue
        matched: bool = False
        diff: EventDiff | None = None
        if not old:
            # they are all new
            diff = diff_event(event,None)
            e.append(diff) if diff else None
            print(f"Found a new event {event["type"]}")
            continue
        for old_event_location, old_event in enumerate(old):
            if not old_event in shadow_clone:
                continue
            score = similarity_score(
                event,old_event,event_location,old_event_location
            )
            if score == 100:
                #We've found an exact copy
                shadow_clone.remove(old_event)
                print(f"Found an exact event {event["type"]}")
                e.append(event)
                matched = True
                break
            elif score > 75:
                # very similar so we'll take it
                diff = diff_event(event,old_event)
                shadow_clone.remove(old_event)
                matched = True
                print(f"Found a close to event {event["type"]} with score {score}")
                e.append(diff) if diff else None
                at_least_one_diff = True
        if not matched:
            # a new event
            print(f"Found a new event {event["type"]}")
            diff = diff_event(event,None)
            e.append(diff) if diff else None
            at_least_one_diff = True
            
    for old_event in shadow_clone:
        # Deleted
        if old_event["type"] in unsupported_events:
            print(f"Found an unsupported event {old_event["type"]}")
            continue
        print(f"Found a deleted {old_event["type"]}")
        diff = diff_event(None,old_event)
        e.append(diff) if diff else None
        at_least_one_diff = True
    return e if e and at_least_one_diff else None


def diff_event(new: EventData | None, old: EventData | None) -> EventDiff | None:

    if new is None and old is not None:
        return SingularEventDiff(diff_type="deleted",data=old)

    if new is not None and old is None:
         return SingularEventDiff(diff_type="created",data=new)

    diff_of_type: None | SpecificEventDiff = None

    if check.is_comment(new) and check.is_comment(old):
        diff_of_type = diff_comment(new,old)
    elif check.is_standard_event(new) and check.is_standard_event(old):
        diff_of_type = standard_diff(new,old)
    elif check.is_else_event(new) and check.is_else_event(old):
        diff_of_type = else_event_diff(new,old)
    elif check.is_while_event(new) and check.is_while_event(old):
        diff_of_type = while_diff(new,old)
    elif check.is_repeat_event(new) and check.is_repeat_event(old):
        diff_of_type = repeat_diff(new,old)
    elif check.is_for_each_event(new) and check.is_for_each_event(old):
        diff_of_type = foreach_diff(new,old)
    elif check.is_for_each_child_event(new) and check.is_for_each_child_event(old):
        diff_of_type = foreach_child_variable_diff(new,old)
    elif check.is_link_event(new) and check.is_link_event(old):
        diff_of_type = link_event_diff()

    if diff_of_type:
        return BaseEventDiff(diff_type="modified",data=diff_of_type)
    else:
        return None