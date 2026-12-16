from typing import Literal, TypedDict, Any, Union
from src.operations.project.types import EventData, InstructionData

type OldType = str | bool | dict | int | list | float| None
type NewType = str | bool | dict | int | list | float| None
type ActionType = Literal["Modified", "Created", "Deleted"]
type EventStore = list[EventData | EventDiff]
class OldNewDiff(TypedDict):
  old: OldType
  new: NewType
  name: str

class ObjectGroupDiff(TypedDict):
  name: str
  diff: OldNewDiff | None
  change: ActionType

class VariableDiff(TypedDict):
  name: str
  var_type: OldNewDiff | None
  default: OldNewDiff | None
  change: ActionType

class ResouceDiff(TypedDict):
  name: str
  change: ActionType
  diff: list[OldNewDiff] | None
  
class LayerDiff(TypedDict):
  name: str
  change: ActionType
  diff: list[OldNewDiff] | None

class InstanceDiff(TypedDict):
  change: ActionType
  diff: list[OldNewDiff] | None
  object_name: str
  display_name: str
  uuid: str


class BehaviourDiff(TypedDict):
  diff: list[OldNewDiff] | None
  change: ActionType
  name: str

class EffectDiff(TypedDict):
  diff: list[OldNewDiff] | None
  change: ActionType
  name: str

class ObjectDiff(TypedDict):
  variables: list[VariableDiff] | None
  behaviours: list[BehaviourDiff] | None
  effects: list[EffectDiff] | None
  name: str
  uuid: str
  change: ActionType

class SceneDiff(TypedDict):
  properties: list[OldNewDiff] | None
  variables: list[VariableDiff] | None
  layers: list[LayerDiff] | None
  instances: list[InstanceDiff] | None
  object_groups: list[ObjectGroupDiff] | None
  objects: list[ObjectDiff] | None
  ui: list[OldNewDiff] | None
  events: EventStore | None

type InstructionDiff = Union[DeletedInstructionDiff, CreatedInstructionDiff, ModifiedInstructionDiff]
class DeletedInstructionDiff(TypedDict):
  type: Literal["Deleted"]
  data: InstructionData

class CreatedInstructionDiff(TypedDict):
  type: Literal["Created"]
  data: InstructionData

class ModifiedInstructionDiff(TypedDict):
  type: Literal["Modified"]
  instr_type: str
  parameters: list[OldNewDiff | str]
  sub_instructions: list[InstructionDiff | InstructionData]


class CommentEventDiff(TypedDict):
  type: Literal["Comment"]
  comment: OldNewDiff | str
  color: OldNewDiff | str

class StandardEventDiff(TypedDict):
  type: Literal["Standard Event"]
  actions: list[InstructionDiff | InstructionData]
  conditions: list[InstructionDiff | InstructionData]
  variables: list[VariableDiff] | None
  properties: list[OldNewDiff] | None

class ElseEventDiff(TypedDict):
  type: Literal["Else Event"]
  actions: list[InstructionDiff | InstructionData]
  conditions: list[InstructionDiff | InstructionData]
  variables: list[VariableDiff] | None
  properties: list[OldNewDiff] | None

class WhileEventDiff(TypedDict):
  type: Literal["While Event"]
  actions: list[InstructionDiff | InstructionData]
  conditions: list[InstructionDiff | InstructionData]
  while_conditions: list[InstructionDiff | InstructionData]
  variables: list[VariableDiff] | None
  properties: list[OldNewDiff] | None
  special_properties: list[OldNewDiff] | None

class RepeatEventDiff(TypedDict):
  type: Literal["Repeat Event"]
  actions: list[InstructionDiff | InstructionData]
  conditions: list[InstructionDiff | InstructionData]
  variables: list[VariableDiff] | None
  properties: list[OldNewDiff] | None
  special_properties: list[OldNewDiff] | None

class ForEachEventDiff(TypedDict):
  type: Literal["Foreach Event"]
  actions: list[InstructionDiff | InstructionData]
  conditions: list[InstructionDiff | InstructionData]
  variables: list[VariableDiff] | None
  properties: list[OldNewDiff] | None
  special_properties: list[OldNewDiff] | None

class ForEachChildVariableEventDiff(TypedDict):
  type: Literal["ForeachChildVariable Event"]
  actions: list[InstructionDiff | InstructionData]
  conditions: list[InstructionDiff | InstructionData]
  variables: list[VariableDiff] | None
  properties: list[OldNewDiff] | None
  special_properties: list[OldNewDiff] | None

class LinkEventDiff(TypedDict):
  type: Literal["Link Event"]
  properties: list[OldNewDiff] | None
  target: str | tuple[str,str]

type SpecificEventDiff = (
    CommentEventDiff | StandardEventDiff | ElseEventDiff | 
    RepeatEventDiff | ForEachEventDiff | ForEachChildVariableEventDiff |
    WhileEventDiff | LinkEventDiff
)

class SingularEventDiff(TypedDict):
  diff_type: Literal["created", "deleted"]
  data: EventData

class BaseEventDiff(TypedDict):
  diff_type: Literal["modified"]
  data: SpecificEventDiff

type EventDiff = Union[SingularEventDiff, BaseEventDiff]

