from typing import TypeGuard, TypeIs
from src.operations.git.diff.types import BaseEventDiff, EventDiff, InstructionDiff, SingularEventDiff, SpecificEventDiff
from src.operations.project.types import CommentEventData, ElseEventData, EventData, ForEachChildVariableEventData, ForEachEventData, InstructionData, LinkEventData, ParentEventData, RepeatEventData, StandardEventData, WhileEventData


def is_comment(evt: EventData | None) -> TypeGuard[CommentEventData]:
    return (evt is not None and evt["type"] == "BuiltinCommonInstructions::Comment")

def is_standard_event(evt: EventData | None) -> TypeGuard[StandardEventData]:
    return (evt is not None and evt["type"] == "BuiltinCommonInstructions::Standard")

def is_else_event(evt: EventData | None) -> TypeGuard[ElseEventData]:
    return (evt is not None and evt["type"] == "BuiltinCommonInstructions::Else")

def is_while_event(evt: EventData | None) -> TypeGuard[WhileEventData]:
    return (evt is not None and evt["type"] == "BuiltinCommonInstructions::While")

def is_repeat_event(evt: EventData | None) -> TypeGuard[RepeatEventData]:
    return (evt is not None and evt["type"] == "BuiltinCommonInstructions::Repeat")

def is_for_each_child_event(evt: EventData | None) -> TypeGuard[ForEachChildVariableEventData]:
    return (evt is not None and evt["type"] == "BuiltinCommonInstructions::ForEachChildVariable")

def is_for_each_event(evt: EventData | None) -> TypeGuard[ForEachEventData]:
    return (evt is not None and evt["type"] == "BuiltinCommonInstructions::ForEach")

def is_link_event(evt: EventData | None) -> TypeGuard[LinkEventData]:
    return (evt is not None and evt["type"] == "BuiltinCommonInstructions::Link")

def is_event_diff(evt: EventData | EventDiff) -> TypeGuard[EventDiff]:
    return isinstance(evt.get("data"),dict) and isinstance(evt.get("diff_type"),str)

def is_event_data(evt: EventData | EventDiff) -> TypeGuard[EventData]:
    return isinstance(evt.get("type"),str)

def is_singular_event_diff(evt: EventDiff | EventData) -> TypeGuard[SingularEventDiff]:
    diff_type = evt.get("diff_type")
    return diff_type == "created" or diff_type == "deleted"

def is_base_event_diff(evt: EventDiff | EventData) -> TypeGuard[BaseEventDiff]:
    diff_type = evt.get("diff_type")
    return diff_type == "modified"

def is_instruction_diff(diff: InstructionData | InstructionDiff) -> TypeIs[InstructionDiff]:
    return isinstance(diff.get('type'),str)

def is_instruction_data(diff: InstructionData | InstructionDiff) -> TypeIs[InstructionData]:
    return not isinstance(diff.get('type'),str)
