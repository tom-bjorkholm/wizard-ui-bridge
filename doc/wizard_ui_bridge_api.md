# Table of Contents

* [wizard\_ui\_bridge.\_ask\_cell](#wizard_ui_bridge._ask_cell)
  * [ask\_cell\_value](#wizard_ui_bridge._ask_cell.ask_cell_value)
* [wizard\_ui\_bridge.form\_defs](#wizard_ui_bridge.form_defs)
  * [value\_out\_of\_range](#wizard_ui_bridge.form_defs.value_out_of_range)
  * [AskFieldCommon](#wizard_ui_bridge.form_defs.AskFieldCommon)
  * [AskTextField](#wizard_ui_bridge.form_defs.AskTextField)
  * [AskIntField](#wizard_ui_bridge.form_defs.AskIntField)
  * [AskPathField](#wizard_ui_bridge.form_defs.AskPathField)
  * [AskYesNoField](#wizard_ui_bridge.form_defs.AskYesNoField)
  * [AskChoiceField](#wizard_ui_bridge.form_defs.AskChoiceField)
  * [AskMultiChoiceField](#wizard_ui_bridge.form_defs.AskMultiChoiceField)
  * [AskFloatField](#wizard_ui_bridge.form_defs.AskFloatField)
  * [AskDateField](#wizard_ui_bridge.form_defs.AskDateField)
  * [AskTimeField](#wizard_ui_bridge.form_defs.AskTimeField)
  * [AskDateTimeField](#wizard_ui_bridge.form_defs.AskDateTimeField)
  * [AskDurationField](#wizard_ui_bridge.form_defs.AskDurationField)
  * [ALL\_ASK\_FIELD\_TYPES](#wizard_ui_bridge.form_defs.ALL_ASK_FIELD_TYPES)
  * [AnswerTextField](#wizard_ui_bridge.form_defs.AnswerTextField)
  * [AnswerIntField](#wizard_ui_bridge.form_defs.AnswerIntField)
  * [AnswerPathField](#wizard_ui_bridge.form_defs.AnswerPathField)
  * [AnswerYesNoField](#wizard_ui_bridge.form_defs.AnswerYesNoField)
  * [AnswerChoiceField](#wizard_ui_bridge.form_defs.AnswerChoiceField)
  * [AnswerMultiChoiceField](#wizard_ui_bridge.form_defs.AnswerMultiChoiceField)
  * [AnswerFloatField](#wizard_ui_bridge.form_defs.AnswerFloatField)
  * [AnswerDateField](#wizard_ui_bridge.form_defs.AnswerDateField)
  * [AnswerTimeField](#wizard_ui_bridge.form_defs.AnswerTimeField)
  * [AnswerDateTimeField](#wizard_ui_bridge.form_defs.AnswerDateTimeField)
  * [AnswerDurationField](#wizard_ui_bridge.form_defs.AnswerDurationField)
  * [PartFormValidationResult](#wizard_ui_bridge.form_defs.PartFormValidationResult)
* [wizard\_ui\_bridge.console](#wizard_ui_bridge.console)
  * [WizardUiBridgeConsole](#wizard_ui_bridge.console.WizardUiBridgeConsole)
    * [\_\_init\_\_](#wizard_ui_bridge.console.WizardUiBridgeConsole.__init__)
    * [ask\_text](#wizard_ui_bridge.console.WizardUiBridgeConsole.ask_text)
    * [supports\_form\_field](#wizard_ui_bridge.console.WizardUiBridgeConsole.supports_form_field)
    * [ask\_yes\_no](#wizard_ui_bridge.console.WizardUiBridgeConsole.ask_yes_no)
    * [ask\_table](#wizard_ui_bridge.console.WizardUiBridgeConsole.ask_table)
    * [ask\_choice](#wizard_ui_bridge.console.WizardUiBridgeConsole.ask_choice)
    * [ask\_multi](#wizard_ui_bridge.console.WizardUiBridgeConsole.ask_multi)
    * [error\_file](#wizard_ui_bridge.console.WizardUiBridgeConsole.error_file)
    * [show](#wizard_ui_bridge.console.WizardUiBridgeConsole.show)
* [wizard\_ui\_bridge.\_start](#wizard_ui_bridge._start)
  * [StartKwargs](#wizard_ui_bridge._start.StartKwargs)
  * [StartArgs](#wizard_ui_bridge._start.StartArgs)
  * [start\_args](#wizard_ui_bridge._start.start_args)
* [wizard\_ui\_bridge.matrix\_helpers](#wizard_ui_bridge.matrix_helpers)
  * [cell\_at](#wizard_ui_bridge.matrix_helpers.cell_at)
  * [valid\_cell\_prefills](#wizard_ui_bridge.matrix_helpers.valid_cell_prefills)
  * [row\_label](#wizard_ui_bridge.matrix_helpers.row_label)
  * [column\_label](#wizard_ui_bridge.matrix_helpers.column_label)
  * [cell\_name](#wizard_ui_bridge.matrix_helpers.cell_name)
  * [row\_name](#wizard_ui_bridge.matrix_helpers.row_name)
  * [column\_name](#wizard_ui_bridge.matrix_helpers.column_name)
  * [message\_name](#wizard_ui_bridge.matrix_helpers.message_name)
  * [compact\_width](#wizard_ui_bridge.matrix_helpers.compact_width)
* [wizard\_ui\_bridge.\_help](#wizard_ui_bridge._help)
  * [HelpKwargs](#wizard_ui_bridge._help.HelpKwargs)
  * [help\_kwargs](#wizard_ui_bridge._help.help_kwargs)
  * [warn\_deprecated](#wizard_ui_bridge._help.warn_deprecated)
  * [accepts\_keyword](#wizard_ui_bridge._help.accepts_keyword)
* [wizard\_ui\_bridge.matrix\_cell\_defs](#wizard_ui_bridge.matrix_cell_defs)
  * [value\_out\_of\_range](#wizard_ui_bridge.matrix_cell_defs.value_out_of_range)
  * [has\_time\_zone](#wizard_ui_bridge.matrix_cell_defs.has_time_zone)
  * [check\_bounds](#wizard_ui_bridge.matrix_cell_defs.check_bounds)
  * [AskCellCommon](#wizard_ui_bridge.matrix_cell_defs.AskCellCommon)
  * [AskLabelCell](#wizard_ui_bridge.matrix_cell_defs.AskLabelCell)
  * [AskTextCell](#wizard_ui_bridge.matrix_cell_defs.AskTextCell)
    * [start\_or\_default](#wizard_ui_bridge.matrix_cell_defs.AskTextCell.start_or_default)
  * [AskRangeCell](#wizard_ui_bridge.matrix_cell_defs.AskRangeCell)
    * [start\_or\_default](#wizard_ui_bridge.matrix_cell_defs.AskRangeCell.start_or_default)
  * [AskIntCell](#wizard_ui_bridge.matrix_cell_defs.AskIntCell)
  * [AskPathCell](#wizard_ui_bridge.matrix_cell_defs.AskPathCell)
  * [AskYesNoCell](#wizard_ui_bridge.matrix_cell_defs.AskYesNoCell)
    * [start\_or\_default](#wizard_ui_bridge.matrix_cell_defs.AskYesNoCell.start_or_default)
  * [AskChoiceCell](#wizard_ui_bridge.matrix_cell_defs.AskChoiceCell)
    * [start\_or\_default](#wizard_ui_bridge.matrix_cell_defs.AskChoiceCell.start_or_default)
  * [AskMultiChoiceCell](#wizard_ui_bridge.matrix_cell_defs.AskMultiChoiceCell)
    * [start\_or\_default](#wizard_ui_bridge.matrix_cell_defs.AskMultiChoiceCell.start_or_default)
  * [AskFloatCell](#wizard_ui_bridge.matrix_cell_defs.AskFloatCell)
  * [AskDateCell](#wizard_ui_bridge.matrix_cell_defs.AskDateCell)
  * [AskTimeCell](#wizard_ui_bridge.matrix_cell_defs.AskTimeCell)
  * [AskDateTimeCell](#wizard_ui_bridge.matrix_cell_defs.AskDateTimeCell)
  * [AskDurationCell](#wizard_ui_bridge.matrix_cell_defs.AskDurationCell)
  * [ALL\_ASK\_CELL\_TYPES](#wizard_ui_bridge.matrix_cell_defs.ALL_ASK_CELL_TYPES)
  * [AnswerTextCell](#wizard_ui_bridge.matrix_cell_defs.AnswerTextCell)
  * [AnswerIntCell](#wizard_ui_bridge.matrix_cell_defs.AnswerIntCell)
  * [AnswerPathCell](#wizard_ui_bridge.matrix_cell_defs.AnswerPathCell)
  * [AnswerYesNoCell](#wizard_ui_bridge.matrix_cell_defs.AnswerYesNoCell)
  * [AnswerChoiceCell](#wizard_ui_bridge.matrix_cell_defs.AnswerChoiceCell)
  * [AnswerMultiChoiceCell](#wizard_ui_bridge.matrix_cell_defs.AnswerMultiChoiceCell)
  * [AnswerFloatCell](#wizard_ui_bridge.matrix_cell_defs.AnswerFloatCell)
  * [AnswerDateCell](#wizard_ui_bridge.matrix_cell_defs.AnswerDateCell)
  * [AnswerTimeCell](#wizard_ui_bridge.matrix_cell_defs.AnswerTimeCell)
  * [AnswerDateTimeCell](#wizard_ui_bridge.matrix_cell_defs.AnswerDateTimeCell)
  * [AnswerDurationCell](#wizard_ui_bridge.matrix_cell_defs.AnswerDurationCell)
* [wizard\_ui\_bridge.arg\_types](#wizard_ui_bridge.arg_types)
  * [AskReader](#wizard_ui_bridge.arg_types.AskReader)
    * [\_\_call\_\_](#wizard_ui_bridge.arg_types.AskReader.__call__)
  * [WizardNavigation](#wizard_ui_bridge.arg_types.WizardNavigation)
  * [WizardBack](#wizard_ui_bridge.arg_types.WizardBack)
  * [WizardCancelLevel](#wizard_ui_bridge.arg_types.WizardCancelLevel)
  * [WizardAbort](#wizard_ui_bridge.arg_types.WizardAbort)
  * [WizardPathKind](#wizard_ui_bridge.arg_types.WizardPathKind)
  * [check\_nullable](#wizard_ui_bridge.arg_types.check_nullable)
  * [check\_choices](#wizard_ui_bridge.arg_types.check_choices)
  * [check\_choice\_args](#wizard_ui_bridge.arg_types.check_choice_args)
  * [check\_multi\_args](#wizard_ui_bridge.arg_types.check_multi_args)
  * [PathAskOptions](#wizard_ui_bridge.arg_types.PathAskOptions)
    * [start\_or\_default](#wizard_ui_bridge.arg_types.PathAskOptions.start_or_default)
  * [TableColumn](#wizard_ui_bridge.arg_types.TableColumn)
  * [TableCell](#wizard_ui_bridge.arg_types.TableCell)
* [wizard\_ui\_bridge.matrix\_defs](#wizard_ui_bridge.matrix_defs)
  * [CellPosition](#wizard_ui_bridge.matrix_defs.CellPosition)
  * [MatrixDimension](#wizard_ui_bridge.matrix_defs.MatrixDimension)
  * [MatrixDimensions](#wizard_ui_bridge.matrix_defs.MatrixDimensions)
    * [fixed](#wizard_ui_bridge.matrix_defs.MatrixDimensions.fixed)
  * [PartMatrixValidationRes](#wizard_ui_bridge.matrix_defs.PartMatrixValidationRes)
  * [MatrixConsoleQuestion](#wizard_ui_bridge.matrix_defs.MatrixConsoleQuestion)
  * [MatrixRequest](#wizard_ui_bridge.matrix_defs.MatrixRequest)
* [wizard\_ui\_bridge.form\_helpers](#wizard_ui_bridge.form_helpers)
  * [live\_validator\_of](#wizard_ui_bridge.form_helpers.live_validator_of)
  * [nullable\_choice](#wizard_ui_bridge.form_helpers.nullable_choice)
  * [unanswered\_value](#wizard_ui_bridge.form_helpers.unanswered_value)
  * [initial\_answer](#wizard_ui_bridge.form_helpers.initial_answer)
  * [answer\_of](#wizard_ui_bridge.form_helpers.answer_of)
  * [valid\_prefills](#wizard_ui_bridge.form_helpers.valid_prefills)
  * [prefill\_value](#wizard_ui_bridge.form_helpers.prefill_value)
  * [prefilled\_field](#wizard_ui_bridge.form_helpers.prefilled_field)
  * [kept\_secret](#wizard_ui_bridge.form_helpers.kept_secret)
  * [typed\_prefill](#wizard_ui_bridge.form_helpers.typed_prefill)
* [wizard\_ui\_bridge.bridge](#wizard_ui_bridge.bridge)
  * [WizardUiBridge](#wizard_ui_bridge.bridge.WizardUiBridge)
    * [ask\_text](#wizard_ui_bridge.bridge.WizardUiBridge.ask_text)
    * [ask\_int](#wizard_ui_bridge.bridge.WizardUiBridge.ask_int)
    * [ask\_path](#wizard_ui_bridge.bridge.WizardUiBridge.ask_path)
    * [ask\_yes\_no](#wizard_ui_bridge.bridge.WizardUiBridge.ask_yes_no)
    * [ask\_choice](#wizard_ui_bridge.bridge.WizardUiBridge.ask_choice)
    * [ask\_multi](#wizard_ui_bridge.bridge.WizardUiBridge.ask_multi)
    * [ask\_table](#wizard_ui_bridge.bridge.WizardUiBridge.ask_table)
    * [ask\_form](#wizard_ui_bridge.bridge.WizardUiBridge.ask_form)
    * [supports\_form\_field](#wizard_ui_bridge.bridge.WizardUiBridge.supports_form_field)
    * [ask\_form\_w\_fake](#wizard_ui_bridge.bridge.WizardUiBridge.ask_form_w_fake)
    * [ask\_matrix\_form](#wizard_ui_bridge.bridge.WizardUiBridge.ask_matrix_form)
    * [error\_file](#wizard_ui_bridge.bridge.WizardUiBridge.error_file)
    * [show](#wizard_ui_bridge.bridge.WizardUiBridge.show)
* [wizard\_ui\_bridge.factory](#wizard_ui_bridge.factory)
  * [textual\_installed](#wizard_ui_bridge.factory.textual_installed)
  * [load\_textual\_bridge](#wizard_ui_bridge.factory.load_textual_bridge)
  * [UiBridgeType](#wizard_ui_bridge.factory.UiBridgeType)
  * [make\_text\_ui\_bridge](#wizard_ui_bridge.factory.make_text_ui_bridge)
* [wizard\_ui\_bridge.\_parse](#wizard_ui_bridge._parse)
  * [NEW\_FIELD\_TYPES](#wizard_ui_bridge._parse.NEW_FIELD_TYPES)
  * [NEW\_CELL\_TYPES](#wizard_ui_bridge._parse.NEW_CELL_TYPES)
  * [parse\_float](#wizard_ui_bridge._parse.parse_float)
  * [parse\_date](#wizard_ui_bridge._parse.parse_date)
  * [parse\_time](#wizard_ui_bridge._parse.parse_time)
  * [parse\_datetime](#wizard_ui_bridge._parse.parse_datetime)
  * [parse\_duration](#wizard_ui_bridge._parse.parse_duration)
  * [format\_duration](#wizard_ui_bridge._parse.format_duration)
  * [format\_new\_value](#wizard_ui_bridge._parse.format_new_value)
  * [ordered\_range\_error](#wizard_ui_bridge._parse.ordered_range_error)
  * [ask\_typed](#wizard_ui_bridge._parse.ask_typed)
  * [resolve\_new](#wizard_ui_bridge._parse.resolve_new)
  * [new\_answer](#wizard_ui_bridge._parse.new_answer)
  * [field\_hint](#wizard_ui_bridge._parse.field_hint)
  * [value\_from\_text](#wizard_ui_bridge._parse.value_from_text)
  * [error\_from\_text](#wizard_ui_bridge._parse.error_from_text)
  * [fake\_field](#wizard_ui_bridge._parse.fake_field)
* [wizard\_ui\_bridge.\_matrix\_console](#wizard_ui_bridge._matrix_console)
  * [ConsoleMatrix](#wizard_ui_bridge._matrix_console.ConsoleMatrix)
    * [\_\_init\_\_](#wizard_ui_bridge._matrix_console.ConsoleMatrix.__init__)
    * [run](#wizard_ui_bridge._matrix_console.ConsoleMatrix.run)
* [wizard\_ui\_bridge.\_fake](#wizard_ui_bridge._fake)
  * [LiveKwargs](#wizard_ui_bridge._fake.LiveKwargs)
  * [ask\_form\_faking](#wizard_ui_bridge._fake.ask_form_faking)
  * [live\_kwargs](#wizard_ui_bridge._fake.live_kwargs)
* [wizard\_ui\_bridge.\_table\_matrix](#wizard_ui_bridge._table_matrix)
  * [TableMatrix](#wizard_ui_bridge._table_matrix.TableMatrix)
    * [\_\_init\_\_](#wizard_ui_bridge._table_matrix.TableMatrix.__init__)
    * [request](#wizard_ui_bridge._table_matrix.TableMatrix.request)
    * [values](#wizard_ui_bridge._table_matrix.TableMatrix.values)
    * [cell\_name](#wizard_ui_bridge._table_matrix.TableMatrix.cell_name)
* [wizard\_ui\_bridge.\_textual\_widgets](#wizard_ui_bridge._textual_widgets)
  * [plain\_tooltip](#wizard_ui_bridge._textual_widgets.plain_tooltip)
* [wizard\_ui\_bridge.bridge\_helpers](#wizard_ui_bridge.bridge_helpers)
  * [ERASE\_TOKEN](#wizard_ui_bridge.bridge_helpers.ERASE_TOKEN)
  * [NO\_CHOICE](#wizard_ui_bridge.bridge_helpers.NO_CHOICE)
  * [check\_text\_args](#wizard_ui_bridge.bridge_helpers.check_text_args)
  * [question\_with\_default](#wizard_ui_bridge.bridge_helpers.question_with_default)
  * [text\_answer](#wizard_ui_bridge.bridge_helpers.text_answer)
  * [path\_answer](#wizard_ui_bridge.bridge_helpers.path_answer)
  * [ask\_yes\_no](#wizard_ui_bridge.bridge_helpers.ask_yes_no)
  * [check\_table\_rows](#wizard_ui_bridge.bridge_helpers.check_table_rows)
  * [check\_row\_bounds](#wizard_ui_bridge.bridge_helpers.check_row_bounds)
  * [run\_table](#wizard_ui_bridge.bridge_helpers.run_table)
  * [fill\_cell](#wizard_ui_bridge.bridge_helpers.fill_cell)
  * [cell\_checker](#wizard_ui_bridge.bridge_helpers.cell_checker)
  * [int\_text](#wizard_ui_bridge.bridge_helpers.int_text)
  * [out\_of\_range](#wizard_ui_bridge.bridge_helpers.out_of_range)
  * [range\_error](#wizard_ui_bridge.bridge_helpers.range_error)
  * [ask\_one](#wizard_ui_bridge.bridge_helpers.ask_one)
  * [offered\_choices](#wizard_ui_bridge.bridge_helpers.offered_choices)
  * [ask\_many](#wizard_ui_bridge.bridge_helpers.ask_many)
  * [match\_token](#wizard_ui_bridge.bridge_helpers.match_token)
  * [multi\_count\_error](#wizard_ui_bridge.bridge_helpers.multi_count_error)
  * [multi\_count\_message](#wizard_ui_bridge.bridge_helpers.multi_count_message)
  * [new\_row\_template](#wizard_ui_bridge.bridge_helpers.new_row_template)
* [wizard\_ui\_bridge.textual\_bridge](#wizard_ui_bridge.textual_bridge)
  * [WizardUiBridgeTextual](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual)
    * [\_\_init\_\_](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.__init__)
    * [ask\_text](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_text)
    * [ask\_path](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_path)
    * [ask\_yes\_no](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_yes_no)
    * [ask\_choice](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_choice)
    * [ask\_multi](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_multi)
    * [ask\_form](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_form)
    * [ask\_matrix\_form](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_matrix_form)
    * [supports\_form\_field](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.supports_form_field)
    * [error\_file](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.error_file)
    * [show](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.show)
* [wizard\_ui\_bridge.\_textual\_cell](#wizard_ui_bridge._textual_cell)
  * [CellInput](#wizard_ui_bridge._textual_cell.CellInput)
    * [\_\_init\_\_](#wizard_ui_bridge._textual_cell.CellInput.__init__)
    * [value](#wizard_ui_bridge._textual_cell.CellInput.value)
    * [answer](#wizard_ui_bridge._textual_cell.CellInput.answer)
    * [error](#wizard_ui_bridge._textual_cell.CellInput.error)
    * [settle](#wizard_ui_bridge._textual_cell.CellInput.settle)
    * [take\_change](#wizard_ui_bridge._textual_cell.CellInput.take_change)
    * [write](#wizard_ui_bridge._textual_cell.CellInput.write)
    * [set\_enabled](#wizard_ui_bridge._textual_cell.CellInput.set_enabled)
    * [wants\_calendar](#wizard_ui_bridge._textual_cell.CellInput.wants_calendar)
    * [open\_dialog](#wizard_ui_bridge._textual_cell.CellInput.open_dialog)
  * [build\_input](#wizard_ui_bridge._textual_cell.build_input)

<a id="wizard_ui_bridge._ask_cell"></a>

# wizard\_ui\_bridge.\_ask\_cell

Ask one form field or matrix cell with the typed ask methods.

The base WizardUiBridge.ask_form() and ask_matrix_form() both ask one
question at a time. Every Ask*Field derives from its Ask*Cell, so a
single function asks either, given the question to show, through the
public typed ask methods of the bridge, which a derived bridge may
override. The help text of the cell is passed as help_text, so a console
user can ask to see it, and its start value as start_value.

<a id="wizard_ui_bridge._ask_cell.ask_cell_value"></a>

#### ask\_cell\_value

```python
def ask_cell_value(bridge: 'WizardUiBridge', question: str,
                   cell: AskCell) -> Optional[PrefillValueType]
```

Ask the value of an input cell or form field and return it.

The value has the answer type of the cell (see PrefillValueType), or
is None for an empty nullable answer. A label cell has no value and
must not be passed.

<a id="wizard_ui_bridge.form_defs"></a>

# wizard\_ui\_bridge.form\_defs

Definitions of types for wizard UI bridge forms.

Wizard UI bridge forms are used when a number of questions should preferably
be asked on a single form (in a GUI, textual or curses implementation).
For a good user experience the user should see all questions at the same time,
and the user should be able to fill in the answers in any order, and change
them before submitting the form.

In a GUI, curses or textual implementation, the form is typically displayed
in a single window, in something like a grid layout, with 2 columns and
2 - 10 rows. The left column contains the questions, and the right column
contains the input fields. Above the grid there is typically a longer question
or instruction, that explains to the user what the form is about. Below the
grid there are typically buttons for submitting the form, canceling the form,
and possibly for going back to a previous form step in a multi-step wizard.

A variant is the matrix form, described in module matrix_cell_defs. Each
Ask*Field of a form derives from the corresponding Ask*Cell of a matrix
form, adding the short question, and each Answer*Field derives from the
corresponding Answer*Cell.

This file defines the data types used to describe the questions and answers of
a form, and the validation callback function that is used to validate the
answers of a partly filled form.

<a id="wizard_ui_bridge.form_defs.value_out_of_range"></a>

#### value\_out\_of\_range

Kept for compatibility, see matrix_cell_defs.value_out_of_range.

<a id="wizard_ui_bridge.form_defs.AskFieldCommon"></a>

## AskFieldCommon Objects

```python
@dataclass
class AskFieldCommon()
```

Common attributes of a field in a form.

Each concrete field is one of the Ask*Field subclasses, so its Python
type already tells the bridge which kind of input to show. There is no
separate kind attribute to keep in sync.

Each Ask*Field derives from its Ask*Cell first and from this class
last, so the constructor arguments start with short_question and
help_text. help_text is declared both here and in AskCellCommon, so
a field type derived only from this class still has it.

Every field also has the keyword-only width hint of AskCellCommon,
for instance AskTextField('Name?', None, width=20).

**Attributes**:

- `short_question` - A short question to be displayed to the user.
  In a GUI implementation this is typically displayed
  as a label in a left column next to the input field.
- `help_text` - Optional help text to be displayed to the user. Could be
  used as tooltip text in a GUI implementation, or as a
  popup message in response to a help button click
  or similar user action.

<a id="wizard_ui_bridge.form_defs.AskTextField"></a>

## AskTextField Objects

```python
@dataclass
class AskTextField(AskTextCell, AskFieldCommon)
```

A text field in a form, see AskFieldCommon and AskTextCell.

<a id="wizard_ui_bridge.form_defs.AskIntField"></a>

## AskIntField Objects

```python
@dataclass
class AskIntField(AskIntCell, AskFieldCommon)
```

An integer field in a form, see AskFieldCommon and AskIntCell.

<a id="wizard_ui_bridge.form_defs.AskPathField"></a>

## AskPathField Objects

```python
@dataclass
class AskPathField(AskPathCell, AskFieldCommon)
```

A path field in a form, see AskFieldCommon and AskPathCell.

<a id="wizard_ui_bridge.form_defs.AskYesNoField"></a>

## AskYesNoField Objects

```python
@dataclass
class AskYesNoField(AskYesNoCell, AskFieldCommon)
```

A yes/no field in a form, see AskFieldCommon and AskYesNoCell.

<a id="wizard_ui_bridge.form_defs.AskChoiceField"></a>

## AskChoiceField Objects

```python
@dataclass
class AskChoiceField(AskChoiceCell, AskFieldCommon)
```

A choice field in a form, see AskFieldCommon and AskChoiceCell.

<a id="wizard_ui_bridge.form_defs.AskMultiChoiceField"></a>

## AskMultiChoiceField Objects

```python
@dataclass
class AskMultiChoiceField(AskMultiChoiceCell, AskFieldCommon)
```

A multi-choice field in a form.

See AskFieldCommon and AskMultiChoiceCell for the attributes.

<a id="wizard_ui_bridge.form_defs.AskFloatField"></a>

## AskFloatField Objects

```python
@dataclass
class AskFloatField(AskFloatCell, AskFieldCommon)
```

A float field in a form, see AskFieldCommon and AskFloatCell.

<a id="wizard_ui_bridge.form_defs.AskDateField"></a>

## AskDateField Objects

```python
@dataclass
class AskDateField(AskDateCell, AskFieldCommon)
```

A date field in a form, see AskFieldCommon and AskDateCell.

<a id="wizard_ui_bridge.form_defs.AskTimeField"></a>

## AskTimeField Objects

```python
@dataclass
class AskTimeField(AskTimeCell, AskFieldCommon)
```

A time field in a form, see AskFieldCommon and AskTimeCell.

<a id="wizard_ui_bridge.form_defs.AskDateTimeField"></a>

## AskDateTimeField Objects

```python
@dataclass
class AskDateTimeField(AskDateTimeCell, AskFieldCommon)
```

A date-time field in a form.

See AskFieldCommon and AskDateTimeCell for the attributes.

<a id="wizard_ui_bridge.form_defs.AskDurationField"></a>

## AskDurationField Objects

```python
@dataclass
class AskDurationField(AskDurationCell, AskFieldCommon)
```

A duration field in a form, see AskFieldCommon and AskDurationCell.

<a id="wizard_ui_bridge.form_defs.ALL_ASK_FIELD_TYPES"></a>

#### ALL\_ASK\_FIELD\_TYPES

Every concrete AskField class, in the order of the AskField union.

A bridge that shows all field types checks membership against this tuple
in supports_form_field(), so a field type added later is reported as
unsupported until this tuple and the bridge are extended together.

<a id="wizard_ui_bridge.form_defs.AnswerTextField"></a>

## AnswerTextField Objects

```python
@dataclass
class AnswerTextField(AnswerTextCell)
```

An answer to a text field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerIntField"></a>

## AnswerIntField Objects

```python
@dataclass
class AnswerIntField(AnswerIntCell)
```

An answer to an integer field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerPathField"></a>

## AnswerPathField Objects

```python
@dataclass
class AnswerPathField(AnswerPathCell)
```

An answer to a path field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerYesNoField"></a>

## AnswerYesNoField Objects

```python
@dataclass
class AnswerYesNoField(AnswerYesNoCell)
```

An answer to a yes/no field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerChoiceField"></a>

## AnswerChoiceField Objects

```python
@dataclass
class AnswerChoiceField(AnswerChoiceCell)
```

An answer to a choice field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerMultiChoiceField"></a>

## AnswerMultiChoiceField Objects

```python
@dataclass
class AnswerMultiChoiceField(AnswerMultiChoiceCell)
```

An answer to a multi-choice field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerFloatField"></a>

## AnswerFloatField Objects

```python
@dataclass
class AnswerFloatField(AnswerFloatCell)
```

An answer to a float field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerDateField"></a>

## AnswerDateField Objects

```python
@dataclass
class AnswerDateField(AnswerDateCell)
```

An answer to a date field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerTimeField"></a>

## AnswerTimeField Objects

```python
@dataclass
class AnswerTimeField(AnswerTimeCell)
```

An answer to a time field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerDateTimeField"></a>

## AnswerDateTimeField Objects

```python
@dataclass
class AnswerDateTimeField(AnswerDateTimeCell)
```

An answer to a date-time field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerDurationField"></a>

## AnswerDurationField Objects

```python
@dataclass
class AnswerDurationField(AnswerDurationCell)
```

An answer to a duration field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.PartFormValidationResult"></a>

## PartFormValidationResult Objects

```python
class PartFormValidationResult(NamedTuple)
```

Result of validating a partly filled form.

**Attributes**:

- `is_valid` - True when the form is valid, False when it is not valid.
- `message` - A message to be displayed to the user, explaining why the
  form is not valid. Empty string when the form is valid.
- `disable_row_idxs` - A tuple of row indexes that should be disabled in the
  form, because what has been filled in so far makes
  these rows irrelevant. For example if output format
  is set to some binary format, then the row(s) that
  ask for character encoding can be disabled, because
  they are irrelevant for the chosen output format.
  Actually disabling these rows is not strictly
  necessary, but it is a good user experience to do so.
- `prefill_values` - Values the validator asks the bridge to place into
  other rows' inputs, as a tuple of (row_index, value)
  pairs. Each value must match the answer type of the
  field in that row. A bridge applies each request
  when the form is first shown and during live editing
  as if the user had typed the value; setting a value
  equal to the one already there is a no-op, so a
  validator that emits a stable value does not loop.
  The validator owns idempotency: it should emit a
  prefill only when it means to fill or overwrite the
  target. A prefill aimed at the row that just changed
  is ignored, so writing back never fights the user's
  current edit; when the form is first shown no row has
  changed, so none is ignored. A prefill aimed at a
  disabled row is still applied, so the value shows in
  the greyed
  row and takes effect if the row is later enabled. A
  row index outside the form, or a value whose type does
  not match the field, raises an exception, since both
  are validator bugs. A choice or multi-choice value not
  among the field's choices, and any prefill of a
  sensitive field, are ignored. prefill_values is a
  live-editing convenience only and is ignored when the
  form is submitted, so an application must still apply
  the same default on submit.

<a id="wizard_ui_bridge.console"></a>

# wizard\_ui\_bridge.console

Console text user interface bridge for a wizard.

This module provides the concrete console bridge used when the wizard
talks to a user through plain text streams. It recognises reserved
navigation tokens so a console user can step back, cancel the current
level or abandon the whole wizard, and the help token ':?', which shows
the help text of the question and then asks the same question again.

A question with a start value shows it as the answer an empty line
keeps, and also recognises the erase token ':e', which gives what an
empty answer gives without the start value: the default, None when
nullable, an empty string for text, and nothing selected for a
multi-choice. This is what a GUI gives when the user empties the input.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole"></a>

## WizardUiBridgeConsole Objects

```python
class WizardUiBridgeConsole(WizardUiBridge)
```

Bridge between the wizard and the console text user interface.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole.__init__"></a>

#### \_\_init\_\_

```python
def __init__(stdout_file: TextIO, stdin_file: TextIO,
             stderr_file: TextIO) -> None
```

Initialize the bridge.

**Arguments**:

- `stdout_file` - Stream to print messages to.
- `stdin_file` - Stream to read user answers from.
- `stderr_file` - Stream to print errors to.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole.ask_text"></a>

#### ask\_text

```python
def ask_text(question: str,
             re_ask_reason: Optional[str] = None,
             nullable: bool = False,
             *,
             default: Optional[str] = None,
             sensitive: bool = False,
             start_value: Optional[str] = None,
             help_text: Optional[str] = None) -> Optional[str]
```

Ask for free text on the console; see WizardUiBridge.ask_text.

The question shows the start value, else the default, in brackets.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole.supports_form_field"></a>

#### supports\_form\_field

```python
def supports_form_field(field: AskField) -> bool
```

Show every form field type; see WizardUiBridge.

The inherited base ask_form() asks each field with the typed ask
methods, so the console form handles the typed float, date, time,
date-time and duration fields as well as the original kinds, and
a nullable choice field through ask_choice(nullable=True).

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole.ask_yes_no"></a>

#### ask\_yes\_no

```python
def ask_yes_no(question: str,
               default: bool,
               re_ask_reason: Optional[str] = None,
               *,
               start_value: Optional[bool] = None,
               help_text: Optional[str] = None) -> bool
```

Ask a yes/no question on the console; see ask_yes_no.

The start value, else the default, is marked in the menu.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole.ask_table"></a>

#### ask\_table

```python
def ask_table(columns: Sequence[TableColumn],
              cells: list[list[TableCell]],
              question: str,
              *,
              re_ask_reason: Optional[str] = None,
              partial_check: Optional[PartialCheck] = None,
              min_rows: Optional[int] = None,
              max_rows: Optional[int] = None,
              help_text: Optional[str] = None) -> list[list[Optional[str]]]
```

Ask the user to fill a table on the console; see ask_table.

With both min_rows and max_rows given the table has a variable
number of rows, edited through a row-menu interface. Otherwise the
fixed rows in cells are filled one editable cell at a time. A cell
that partial_check rejects is asked again until it is accepted.

**Raises**:

- `ValueError` - A row of cells does not hold one cell per column,
  or a variable number of rows breaks
  0 <= min_rows <= len(cells) <= max_rows.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole.ask_choice"></a>

#### ask\_choice

```python
def ask_choice(question: str,
               *,
               choices: Sequence[str],
               default: Optional[str] = None,
               re_ask_reason: Optional[str] = None,
               nullable: bool = False,
               start_value: Optional[str] = None,
               help_text: Optional[str] = None) -> Optional[str]
```

Ask one choice on the console; see WizardUiBridge.ask_choice.

A nullable choice adds the menu line '0: (none)'. Answering 0, or
giving an empty answer with no start value, then selects no
choice. The start value, else the default, is marked in the menu.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole.ask_multi"></a>

#### ask\_multi

```python
def ask_multi(question: str,
              *,
              choices: Sequence[str],
              default: Optional[Sequence[str]] = None,
              min_select: int = 0,
              max_select: Optional[int] = None,
              re_ask_reason: Optional[str] = None,
              start_value: Optional[Sequence[str]] = None,
              help_text: Optional[str] = None) -> list[str]
```

Ask several choices on the console; see WizardUiBridge.ask_multi.

The start value, else the default, is marked in the menu.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole.error_file"></a>

#### error\_file

```python
def error_file() -> TextIO
```

Return the stream used for validation diagnostics.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole.show"></a>

#### show

```python
def show(message: str) -> None
```

Show a message to the user.

This method prints the message to the console.

**Arguments**:

- `message` - The message to show the user.

<a id="wizard_ui_bridge._start"></a>

# wizard\_ui\_bridge.\_start

Pass a start value only to the ask methods that accept it.

The typed ask methods gained a keyword-only start_value parameter after
bridges outside this package were written. The code of this package
calls them through start_args(). For a method that does not accept
start_value yet, the start value is passed as the default instead, and
the question is not nullable. A DeprecationWarning names the method.
The question then still starts with the value, but an emptied answer
gives the start value and never None, as before start_value existed.

<a id="wizard_ui_bridge._start.StartKwargs"></a>

## StartKwargs Objects

```python
class StartKwargs(TypedDict, Generic[_V])
```

The keyword arguments that carry a start value to an ask method.

<a id="wizard_ui_bridge._start.StartArgs"></a>

## StartArgs Objects

```python
class StartArgs(NamedTuple, Generic[_V, _D])
```

The default, nullable and start keyword arguments for a method.

<a id="wizard_ui_bridge._start.start_args"></a>

#### start\_args

```python
def start_args(method: Callable[..., object],
               start_value: Optional[_V],
               default: _D,
               nullable: bool = False) -> StartArgs[_V, _D]
```

Return how to pass default, nullable and start_value to method.

With no start value, default and nullable are passed unchanged. A
method that takes start_value, by name or as **kwargs, also gets
the start value. Any other method gets the start value as its
default and nullable False, and a DeprecationWarning names it.

<a id="wizard_ui_bridge.matrix_helpers"></a>

# wizard\_ui\_bridge.matrix\_helpers

Helpers shared by the bridges that show a matrix form question.

A bridge builds the cells of a matrix form from the MatrixCellSpec of the
request with cell_at(), applies the prefills of a partial validator with
valid_cell_prefills(), and names a cell in its own message with
message_name(), which uses the CellNamer of the request and falls back
to cell_name(). A bridge asking one cell at a time names it with
row_name() and column_name(). The cells of the current shape are given
to all but cell_at() and compact_width() as a grid of AskCells, one
sequence per row. A bridge showing the whole matrix sizes an input with
no width hint by compact_width(), so a matrix of many columns stays
narrow and every such bridge agrees on the widths.

<a id="wizard_ui_bridge.matrix_helpers.cell_at"></a>

#### cell\_at

```python
def cell_at(spec: MatrixCellSpec, position: CellPosition) -> AskCell
```

Return the AskCell the specification gives for a position.

A generator is called with the position. A 2D sequence gives the
cell at the position, repeating its last row below the sequence and
the last cell of a row to the right of that row, as described for
MatrixCellSpec.

**Raises**:

- `ValueError` - The sequence, or the row used, has no cells.
- `TypeError` - The specification gave no AskCell for the position.

<a id="wizard_ui_bridge.matrix_helpers.valid_cell_prefills"></a>

#### valid\_cell\_prefills

```python
def valid_cell_prefills(
    cells: Sequence[Sequence[AskCell]], changed: Optional[CellPosition],
    prefill_values: PrefillCellValues
) -> Iterator[tuple[CellPosition, PrefillValueType]]
```

Yield the prefill requests a bridge should apply, validated.

cells is the grid of the current shape and changed the cell that
just changed, or None after a shape change. Each yielded (position,
value) pair is ready to place into the input of that cell. The rules
are those of PartMatrixValidationRes.prefill_values: a prefill aimed
at the changed cell is skipped; a position outside the matrix raises
IndexError, and a label cell or a value of the wrong type raises
TypeError; a choice value not among the cell's choices and any
prefill of a sensitive cell are dropped.

<a id="wizard_ui_bridge.matrix_helpers.row_label"></a>

#### row\_label

```python
def row_label(cells: Sequence[Sequence[AskCell]],
              position: CellPosition) -> Optional[str]
```

Return the nearest label text to the left of a cell, or None.

Labels whose text is blank, such as an empty corner, are skipped.

<a id="wizard_ui_bridge.matrix_helpers.column_label"></a>

#### column\_label

```python
def column_label(cells: Sequence[Sequence[AskCell]],
                 position: CellPosition) -> Optional[str]
```

Return the nearest label text above a cell, or None.

Labels whose text is blank, such as an empty corner, are skipped.

<a id="wizard_ui_bridge.matrix_helpers.cell_name"></a>

#### cell\_name

```python
def cell_name(cells: Sequence[Sequence[AskCell]],
              position: CellPosition) -> str
```

Return a name of a cell for a message shown to the user.

The name is the row label and the column label of the cell joined
with ' / ', such as 'Bob / Tue'. Where a label is missing, the 1-based
row or column number takes its place, such as 'Row 2 / Start date'.

<a id="wizard_ui_bridge.matrix_helpers.row_name"></a>

#### row\_name

```python
def row_name(cells: Sequence[Sequence[AskCell]],
             position: CellPosition) -> str
```

Return the row label of a cell, or its 1-based row as 'Row 2'.

<a id="wizard_ui_bridge.matrix_helpers.column_name"></a>

#### column\_name

```python
def column_name(cells: Sequence[Sequence[AskCell]],
                position: CellPosition) -> str
```

Return the column label of a cell, or 'Column 3' when it has none.

<a id="wizard_ui_bridge.matrix_helpers.message_name"></a>

#### message\_name

```python
def message_name(namer: Optional[CellNamer], answers: AnswerCells,
                 cells: Sequence[Sequence[AskCell]],
                 position: CellPosition) -> str
```

Return the name of a cell for a message the bridge writes itself.

The CellNamer of the request names the cell when it is given and
returns a non-empty name; otherwise cell_name() does.

<a id="wizard_ui_bridge.matrix_helpers.compact_width"></a>

#### compact\_width

```python
def compact_width(cell: AskCell) -> Optional[int]
```

Return the default text width of a matrix input, in characters.

This is the width of the text part of the input of a cell that has
no width hint, narrower than a form row, since a matrix shows many
inputs side by side. A typed input fits a typical value rather than
its format hint, and a choice or multi-choice input fits its longest
choice. A yes/no check box has no text part and a label no input, so
both give None.

<a id="wizard_ui_bridge._help"></a>

# wizard\_ui\_bridge.\_help

Pass a help text only to the ask methods and readers that accept it.

The typed ask methods, ask_table() and the AskReader of the table helpers
gained a keyword-only help_text parameter after bridges outside this
package were written. The code of this package calls them through
help_kwargs(), which leaves the help text out, with a DeprecationWarning,
for a method or reader that does not accept it yet, so an older bridge
keeps working until it is updated.

<a id="wizard_ui_bridge._help.HelpKwargs"></a>

## HelpKwargs Objects

```python
class HelpKwargs(TypedDict)
```

The keyword arguments that carry a help text to an ask method.

<a id="wizard_ui_bridge._help.help_kwargs"></a>

#### help\_kwargs

```python
def help_kwargs(method: Callable[..., object],
                help_text: Optional[str]) -> HelpKwargs
```

Return help_text as keyword arguments for method, if it takes them.

A method that takes neither a help_text parameter nor **kwargs gets
no keyword arguments, and a DeprecationWarning names the method.

<a id="wizard_ui_bridge._help.warn_deprecated"></a>

#### warn\_deprecated

```python
def warn_deprecated(message: str) -> None
```

Warn of a deprecated use, naming the caller outside this package.

The warning is attributed to the first line of code outside this
package on the way here, such as the wizard's call, not to a line of
this package, so the caller's warning filters apply to it.

<a id="wizard_ui_bridge._help.accepts_keyword"></a>

#### accepts\_keyword

```python
def accepts_keyword(method: Callable[..., object], name: str) -> bool
```

Return whether method takes the keyword name, or any **kwargs.

A positional-only parameter of that name cannot be given by keyword.

<a id="wizard_ui_bridge.matrix_cell_defs"></a>

# wizard\_ui\_bridge.matrix\_cell\_defs

Definitions of cell types for wizard UI bridge matrix forms.

A matrix form asks a single context setting question on the top of the
screen, followed by a matrix of cells. Each cell typically represents a
single input field for a validated input. However, a cell may also be a
label that is only text displayed with no input. Typically the label cells
are used to name the rows and columns of the matrix, but they are not
limited to the edges; they can appear anywhere in the grid to provide
context or labels for the input cells. The matrix form also has a
feed-back area, typically below the grid, where validation messages or
other contextual information can be displayed to the user.

One example of a matrix form is a list of contractors, one contractor
per row in the matrix, with a column containing the name,
another column the start date as date picker, yet another column the
end date as date picker, the last column the file name of the contract
as file picker.

An Ask*Cell is like the corresponding Ask*Field of a form, except that
no question is asked per cell. Each Ask*Field derives from its Ask*Cell,
so code written for a cell also handles the corresponding form field.
Likewise each Answer*Field derives from its Answer*Cell.

The request, dimensions and validator of a matrix form are defined in
module matrix_defs.

Start value: every input cell, and every form field, can start with a
value of its own, separate from its default. The default is what an
empty answer gives; the keyword-only start_value is only where the input
starts, and the user may keep it, change it or empty it. An input starts
with its start_value when that is not None, else with its default (see
the start_or_default property of each cell). Emptying the input gives
what an empty answer gives without a start value: the default, None
when nullable, an empty string for text, nothing selected for a
multi-choice, and otherwise an answer that is not yet valid. So unlike
a default, a start_value may be combined with nullable. A start_value
follows the same rules as a default: a choice, within the bounds, and
not allowed on sensitive text. A path cell holds it in its
PathAskOptions. A console bridge shows the start value as the answer
Enter keeps and offers ':e' to empty the input.

<a id="wizard_ui_bridge.matrix_cell_defs.value_out_of_range"></a>

#### value\_out\_of\_range

```python
def value_out_of_range(value: _OrderedT, minimum: Optional[_OrderedT],
                       maximum: Optional[_OrderedT]) -> bool
```

Return whether value lies outside the inclusive bounds.

<a id="wizard_ui_bridge.matrix_cell_defs.has_time_zone"></a>

#### has\_time\_zone

```python
def has_time_zone(value: object) -> bool
```

Return whether value is a time or date-time with a time zone.

Python cannot compare such a value with one without a time zone.

<a id="wizard_ui_bridge.matrix_cell_defs.check_bounds"></a>

#### check\_bounds

```python
def check_bounds(minimum: Optional[_OrderedValue],
                 maximum: Optional[_OrderedValue],
                 default: Optional[_OrderedValue],
                 start_value: Optional[_OrderedValue] = None) -> None
```

Raise ValueError when ordered bounds, default or start disagree.

Each given value must also be one a user can type back: a float must
be finite and a duration must not be negative. Times and date-times
must all have a time zone or all have none, so that they compare.

<a id="wizard_ui_bridge.matrix_cell_defs.AskCellCommon"></a>

## AskCellCommon Objects

```python
@dataclass
class AskCellCommon()
```

Common attributes of a cell in a matrix form.

Each concrete cell is one of the Ask*Cell subclasses, so its Python
type already tells the bridge which kind of input to show.

**Attributes**:

- `help_text` - Optional help text to be displayed to the user. Could be
  used as tooltip text in a GUI implementation, or as a
  popup message in response to a help button click
  or similar user action.
- `width` - Optional hint for the width of the cell's input, in
  characters, or None to let the bridge choose. It is only a
  hint, and the shown width is approximate, depending on the
  fonts and widgets of the UI; a UI may also ignore it, as a
  console does. It sizes the text part of an input, not a
  button beside it such as Browse or Pick, and the list of a
  multi-choice cell. On a label cell it is the width at which
  the text wraps. A yes/no check box has no text part, so it
  ignores the hint. It is keyword-only, and must be an int of
  at least 1: any other type, a bool included, raises
  TypeError, and a smaller int raises ValueError.

<a id="wizard_ui_bridge.matrix_cell_defs.AskLabelCell"></a>

## AskLabelCell Objects

```python
@dataclass
class AskLabelCell(AskCellCommon)
```

A label cell in a matrix form, only text with no input.

A label cell typically names a row or a column of the matrix, but it
can be placed anywhere in the grid. It gives no answer, so its
position in the answers of a matrix form holds None.

Help text is seldom needed on a label, so unlike the input cells a
label cell defaults help_text to None. It is keyword-only, so the
text comes first: AskLabelCell('Name') or
AskLabelCell('Name', help_text='...').

**Attributes**:

- `text` - The text displayed in the cell.
- `help_text` - Optional help text, as for any cell; None by default.
- `bold` - A hint to show the text in bold, for instance to make a
  header stand out. A UI that cannot show bold text ignores
  it, so the look is not guaranteed. Keyword-only.
- `italic` - A hint to show the text in italics, ignored like bold by
  a UI that cannot show it. Keyword-only.

<a id="wizard_ui_bridge.matrix_cell_defs.AskTextCell"></a>

## AskTextCell Objects

```python
@dataclass
class AskTextCell(AskCellCommon)
```

A text cell in a matrix form.

**Attributes**:

- `nullable` - When True an empty answer is reported as None. When
  False an empty answer with no default is the empty
  string. Not allowed together with a default, which
  raises ValueError.
- `default` - The value returned when user fills in nothing, or None for
  no default. In a GUI implementation this is typically shown
  as the starting value in the input field, unless a
  start_value is given, and the user can change it.
- `sensitive` - True when the bridge must avoid echoing the entered text,
  such as for passwords. Neither a default nor a
  start_value is allowed for a sensitive question.
- `start_value` - The text the input starts with, or None to start
  with the default. Keyword-only. See Start value in the
  module docstring.

<a id="wizard_ui_bridge.matrix_cell_defs.AskTextCell.start_or_default"></a>

#### start\_or\_default

```python
@property
def start_or_default() -> Optional[str]
```

Return the text the input starts with: start_value or default.

<a id="wizard_ui_bridge.matrix_cell_defs.AskRangeCell"></a>

## AskRangeCell Objects

```python
@dataclass
class AskRangeCell(AskCellCommon, Generic[_OrderedT])
```

A cell in a matrix form for an ordered value with optional bounds.

This is the common base of the integer, float, date, time, date-time
and duration cells, so a bridge can handle their shared attributes
once.

**Attributes**:

- `nullable` - When True an empty answer is reported as None. When
  False an empty answer with no default will be re-asked
  until the user fills in a valid value. Not allowed
  together with a default, which raises ValueError.
- `default` - The value returned when user fills in nothing, or None for
  no default. In a GUI implementation this is typically shown
  as the starting value in the input field, unless a
  start_value is given, and the user can change it.
- `min_value` - The minimum allowed value, or None for no minimum.
  The min value is inclusive.
- `max_value` - The maximum allowed value, or None for no maximum.
  The max value is inclusive.
- `start_value` - The value the input starts with, or None to start
  with the default. It must lie within the bounds.
  Keyword-only. See Start value in the
  module docstring.

<a id="wizard_ui_bridge.matrix_cell_defs.AskRangeCell.start_or_default"></a>

#### start\_or\_default

```python
@property
def start_or_default() -> Optional[_OrderedT]
```

Return the value the input starts with: start_value or default.

<a id="wizard_ui_bridge.matrix_cell_defs.AskIntCell"></a>

## AskIntCell Objects

```python
@dataclass
class AskIntCell(AskRangeCell[int])
```

An integer cell in a matrix form.

<a id="wizard_ui_bridge.matrix_cell_defs.AskPathCell"></a>

## AskPathCell Objects

```python
@dataclass
class AskPathCell(AskCellCommon)
```

A path cell in a matrix form.

In a GUI implementation this is typically displayed as a text input field
with a button next to it that opens a file/directory chooser dialog.

**Attributes**:

- `path_options` - Options for how the path question is asked, including
  whether the path must exist, whether it must be a file
  or a directory, and its default and start_value.

<a id="wizard_ui_bridge.matrix_cell_defs.AskYesNoCell"></a>

## AskYesNoCell Objects

```python
@dataclass
class AskYesNoCell(AskCellCommon)
```

A yes/no cell in a matrix form.

In a GUI implementation this is typically displayed as a checkbox or a
toggle button.

**Attributes**:

- `default` - The boolean value used when the user makes no explicit
  choice. In a GUI implementation this is typically shown as
  the starting value in the checkbox or toggle, unless a
  start_value is given, and the user can change it.
- `start_value` - The value the check box or toggle starts with, or
  None to start with the default. Keyword-only. See
  Start value in the module docstring.

<a id="wizard_ui_bridge.matrix_cell_defs.AskYesNoCell.start_or_default"></a>

#### start\_or\_default

```python
@property
def start_or_default() -> bool
```

Return the value the input starts with: start_value or default.

<a id="wizard_ui_bridge.matrix_cell_defs.AskChoiceCell"></a>

## AskChoiceCell Objects

```python
@dataclass
class AskChoiceCell(AskCellCommon)
```

A choice cell in a matrix form.

In a GUI implementation this is typically displayed as a dropdown list
or a set of radio buttons.

**Attributes**:

- `choices` - The allowed choices for the answer.
- `default` - The value returned when user fills in nothing, or None for
  no default. In a GUI implementation this is typically shown
  as the starting value in the input field, unless a
  start_value is given, and the user can change it. It must
  be one of choices, or ValueError is raised.
- `nullable` - When True the user may leave the choice empty, which is
  reported as None. When False an empty choice with no
  default is not a valid final answer. Not allowed
  together with a default, which raises ValueError.
- `start_value` - The choice the input starts with, or None to start
  with the default. It must be one of choices.
  Keyword-only. See Start value in the
  module docstring.

<a id="wizard_ui_bridge.matrix_cell_defs.AskChoiceCell.start_or_default"></a>

#### start\_or\_default

```python
@property
def start_or_default() -> Optional[str]
```

Return the choice the input starts with: start_value or default.

<a id="wizard_ui_bridge.matrix_cell_defs.AskMultiChoiceCell"></a>

## AskMultiChoiceCell Objects

```python
@dataclass
class AskMultiChoiceCell(AskCellCommon)
```

A multi-choice cell in a matrix form.

In a GUI implementation this is typically displayed as a list of checkboxes
or a list of items with multiple selection enabled.

**Attributes**:

- `choices` - The allowed choices for the answer.
- `default` - The values returned when user fills in nothing, or None for
  no default. In a GUI implementation this is typically shown
  as the starting value in the input field, unless a
  start_value is given, and the user can change it. It must
  name distinct choices, at most max_select of them, but may
  name fewer than min_select.
- `min_select` - The minimum number of choices that must be selected.
- `max_select` - The maximum number of choices that can be selected,
  or None for no maximum. The bounds must satisfy
  0 <= min_select <= max_select <= len(choices).
- `start_value` - The choices the input starts with, or None to start
  with the default. It follows the rules of a default.
  Emptying the selection selects nothing, not the
  default. Keyword-only. See Start value in the
  module docstring.
  
  A default, start_value or bounds breaking these rules raise ValueError.

<a id="wizard_ui_bridge.matrix_cell_defs.AskMultiChoiceCell.start_or_default"></a>

#### start\_or\_default

```python
@property
def start_or_default() -> Optional[Sequence[str]]
```

Return the choices the input starts with: start_value or default.

<a id="wizard_ui_bridge.matrix_cell_defs.AskFloatCell"></a>

## AskFloatCell Objects

```python
@dataclass
class AskFloatCell(AskRangeCell[float])
```

A float cell in a matrix form.

<a id="wizard_ui_bridge.matrix_cell_defs.AskDateCell"></a>

## AskDateCell Objects

```python
@dataclass
class AskDateCell(AskRangeCell[date])
```

A date cell in a matrix form.

In a GUI implementation this is typically displayed as a text input field
with a button next to it that opens a date chooser dialog.

<a id="wizard_ui_bridge.matrix_cell_defs.AskTimeCell"></a>

## AskTimeCell Objects

```python
@dataclass
class AskTimeCell(AskRangeCell[time])
```

A time cell in a matrix form.

<a id="wizard_ui_bridge.matrix_cell_defs.AskDateTimeCell"></a>

## AskDateTimeCell Objects

```python
@dataclass
class AskDateTimeCell(AskRangeCell[datetime])
```

A date-time cell in a matrix form.

In a GUI implementation this is typically displayed as a text input field
with a button next to it that opens a date-time chooser dialog for the
date part.

<a id="wizard_ui_bridge.matrix_cell_defs.AskDurationCell"></a>

## AskDurationCell Objects

```python
@dataclass
class AskDurationCell(AskRangeCell[timedelta])
```

A duration cell in a matrix form.

<a id="wizard_ui_bridge.matrix_cell_defs.ALL_ASK_CELL_TYPES"></a>

#### ALL\_ASK\_CELL\_TYPES

Every concrete AskCell class, in the order of the AskCell union.

A bridge that shows all cell types checks membership against this tuple,
so a cell type added later is reported as unsupported until this tuple
and the bridge are extended together. Since every Ask*Field derives from
its Ask*Cell, an isinstance check against this tuple also accepts fields.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerTextCell"></a>

## AnswerTextCell Objects

```python
@dataclass
class AnswerTextCell()
```

An answer to a text cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The value of the answer, or None when the user did not fill in
  anything and the cell is nullable.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerIntCell"></a>

## AnswerIntCell Objects

```python
@dataclass
class AnswerIntCell()
```

An answer to an integer cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The value of the answer, or None when the user did not fill in
  anything and the cell is nullable.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerPathCell"></a>

## AnswerPathCell Objects

```python
@dataclass
class AnswerPathCell()
```

An answer to a path cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The value of the answer, or None when the user did not fill in
  anything and the cell is nullable.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerYesNoCell"></a>

## AnswerYesNoCell Objects

```python
@dataclass
class AnswerYesNoCell()
```

An answer to a yes/no cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The value of the answer.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerChoiceCell"></a>

## AnswerChoiceCell Objects

```python
@dataclass
class AnswerChoiceCell()
```

An answer to a choice cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The chosen value, one of the choices, or None. A final
  answer is None only when the choice is nullable and left
  empty, or when the choice is disabled by a partial validator
  because it is irrelevant given the current state of the form.
  Otherwise None only tells a partial validator that a choice
  with no default has not been answered yet: a bridge makes
  sure such a choice is answered before the form is submitted
  for final validation.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerMultiChoiceCell"></a>

## AnswerMultiChoiceCell Objects

```python
@dataclass
class AnswerMultiChoiceCell()
```

An answer to a multi-choice cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The values of the answer.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerFloatCell"></a>

## AnswerFloatCell Objects

```python
@dataclass
class AnswerFloatCell()
```

An answer to a float cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The value of the answer, or None when the user did not fill in
  anything and the cell is nullable.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerDateCell"></a>

## AnswerDateCell Objects

```python
@dataclass
class AnswerDateCell()
```

An answer to a date cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The value of the answer, or None when the user did not fill in
  anything and the cell is nullable.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerTimeCell"></a>

## AnswerTimeCell Objects

```python
@dataclass
class AnswerTimeCell()
```

An answer to a time cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The value of the answer, or None when the user did not fill in
  anything and the cell is nullable.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerDateTimeCell"></a>

## AnswerDateTimeCell Objects

```python
@dataclass
class AnswerDateTimeCell()
```

An answer to a date-time cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The value of the answer, or None when the user did not fill in
  anything and the cell is nullable.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerDurationCell"></a>

## AnswerDurationCell Objects

```python
@dataclass
class AnswerDurationCell()
```

An answer to a duration cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The value of the answer, or None when the user did not fill in
  anything and the cell is nullable.

<a id="wizard_ui_bridge.arg_types"></a>

# wizard\_ui\_bridge.arg\_types

Types used as arguments to the WizardUiBridge class.

<a id="wizard_ui_bridge.arg_types.AskReader"></a>

## AskReader Objects

```python
class AskReader(Protocol)
```

A reader of one raw user answer, used by the table helpers.

It takes a prompt, an optional re-ask reason, optional choices and a
keyword-only help text, and returns the raw user answer as text or a
0-based choice index. The shared table helpers take one, so every
bridge that fills a table one cell at a time supplies its own reader
and shares the table code. A reader without the help_text parameter
still works but is deprecated: the table helpers then leave the help
text out and issue a DeprecationWarning.

<a id="wizard_ui_bridge.arg_types.AskReader.__call__"></a>

#### \_\_call\_\_

```python
def __call__(question: str,
             re_ask_reason: Optional[str],
             choices: Optional[Sequence[str]],
             *,
             help_text: Optional[str] = None) -> str | int
```

Ask one question and return the raw answer.

**Arguments**:

- `question` - The prompt to show.
- `re_ask_reason` - The reason for re-asking, or None.
- `choices` - The choices to offer as a menu, or None for text.
- `help_text` - The help text to show when the user asks for help,
  or None when there is no help.

<a id="wizard_ui_bridge.arg_types.WizardNavigation"></a>

## WizardNavigation Objects

```python
class WizardNavigation(Exception)
```

Base class for wizard navigation requests raised by a bridge.

A user interface raises a subclass of this exception from an ask
method when the user wants to move within the wizard instead of
answering the current question. The wizard keeps these distinct from
validation errors, so its retry loops never catch them and they
reach the navigation driver unchanged.

<a id="wizard_ui_bridge.arg_types.WizardBack"></a>

## WizardBack Objects

```python
class WizardBack(WizardNavigation)
```

Request to return to the previous wizard question.

A bridge raises this when the user chooses "back". The wizard
restores the data collected before the previous question and asks
that question again. Raised at the first question of one wizard call
it has no earlier question within that call, so the wizard lets it
propagate out to the application. The application can then step back
in its own outer navigation, for instance to the previous section.

<a id="wizard_ui_bridge.arg_types.WizardCancelLevel"></a>

## WizardCancelLevel Objects

```python
class WizardCancelLevel(WizardNavigation)
```

Request to leave the current level and change what opened it.

A bridge raises this when the user asks to step out of the current
level of questions, such as a table of detail values or a group of
questions that exist only because of an earlier choice.
Unlike WizardBack, which moves to the previous question at the same
level, this asks to return to the question one level out whose answer
opened the current level, so the user can change that answer. The
answers collected at the current level are not recorded as answers,
but a well crafted wizard keeps them in memory as drafts so that
they can be offered as defaults if the user returns to the level and
provided that answers to other questions have not invalidated them.

Each level's driver catches this from the level it opened and re-asks
the opening question. When the current level has no enclosing level,
the outermost driver cannot step out; following this contract it
re-asks the current question and tells the user there is no outer
level. Nesting may be arbitrarily deep: each driver either handles the
request for the level it opened or lets it propagate further out.

<a id="wizard_ui_bridge.arg_types.WizardAbort"></a>

## WizardAbort Objects

```python
class WizardAbort(WizardNavigation)
```

Request to abandon the whole wizard.

A bridge raises this when the user gives up entirely. The wizard does
not catch it; it propagates out of the wizard call so the application
can stop the questioning session.

<a id="wizard_ui_bridge.arg_types.WizardPathKind"></a>

## WizardPathKind Objects

```python
class WizardPathKind(Enum)
```

Expected path type and existence for a path question.

<a id="wizard_ui_bridge.arg_types.check_nullable"></a>

#### check\_nullable

```python
def check_nullable(nullable: bool, has_default: bool) -> None
```

Raise ValueError when nullable is combined with a default.

A None answer means that nothing is filled in or selected, while a
default fills in a value for an empty answer, so asking for both is
a contradiction and a programming error in the calling code.

**Arguments**:

- `nullable` - Whether an empty answer is reported as None.
- `has_default` - Whether a default value is given.

**Raises**:

- `ValueError` - Both nullable and has_default are True.

<a id="wizard_ui_bridge.arg_types.check_choices"></a>

#### check\_choices

```python
def check_choices(choices: Sequence[str]) -> None
```

Raise an error unless choices is a sequence of distinct strings.

A lone string is itself a sequence of strings, so passed where a
sequence of choices belongs it would offer its characters instead.

**Raises**:

- `TypeError` - choices is a str.
- `ValueError` - A choice is repeated, so it could not be told apart.

<a id="wizard_ui_bridge.arg_types.check_choice_args"></a>

#### check\_choice\_args

```python
def check_choice_args(choices: Sequence[str],
                      default: Optional[str],
                      nullable: bool,
                      start_value: Optional[str] = None) -> None
```

Raise an error when single-choice arguments contradict each other.

**Arguments**:

- `choices` - The choices offered.
- `default` - The choice selected by an empty answer, or None.
- `nullable` - Whether no choice is allowed, reported as None.
- `start_value` - The choice the question starts with, or None.

**Raises**:

- `TypeError` - choices is a str, see check_choices().
- `ValueError` - choices repeats a choice, choices is empty while no
  choice is not allowed, default or start_value is not
  one of choices, or default is given together with
  nullable.

<a id="wizard_ui_bridge.arg_types.check_multi_args"></a>

#### check\_multi\_args

```python
def check_multi_args(choices: Sequence[str],
                     default: Optional[Sequence[str]],
                     min_select: int,
                     max_select: Optional[int],
                     start_value: Optional[Sequence[str]] = None) -> None
```

Raise ValueError when multi-choice arguments contradict each other.

The selection bounds must be satisfiable, so 0 <= min_select <=
max_select <= len(choices), where a max_select of None stands for
len(choices). A default must name distinct choices, at most
max_select of them. It may name fewer than min_select, leaving the
rest of the selection for the user to make deliberately. A
start_value follows the same rules as a default.

**Arguments**:

- `choices` - The choices offered.
- `default` - The choices pre-selected by an empty answer, or None.
- `min_select` - The smallest acceptable number of choices.
- `max_select` - The largest acceptable number of choices, or None.
- `start_value` - The choices the question starts with, or None.

**Raises**:

- `TypeError` - choices is a str, see check_choices().
- `ValueError` - choices repeats a choice, the bounds cannot be
  satisfied, or default or start_value names a value
  that is not a choice, names a choice twice or names
  more than max_select choices.

<a id="wizard_ui_bridge.arg_types.PathAskOptions"></a>

## PathAskOptions Objects

```python
@dataclass(frozen=True)
class PathAskOptions()
```

Options for a path question.

**Attributes**:

- `kind` - The expected path type and existence.
- `nullable` - When True an empty answer is reported as None. Not
  allowed together with a default.
- `default` - The path returned by an empty answer, or None for no
  default.
- `start_value` - The path the question starts with, or None to start
  with the default. It only sets where the input
- `starts` - an answer the user empties still means what
  an empty answer means, so nullable may be combined
  with a start_value. Keyword-only.

<a id="wizard_ui_bridge.arg_types.PathAskOptions.start_or_default"></a>

#### start\_or\_default

```python
@property
def start_or_default() -> Optional[Path]
```

Return the path the input starts with: start_value or default.

<a id="wizard_ui_bridge.arg_types.TableColumn"></a>

## TableColumn Objects

```python
@dataclass(frozen=True)
class TableColumn()
```

Header and editability for one whole column of a table question.

A table question describes its columns once. Read-only columns show
fixed text the user cannot edit, such as a column of parameter names.
Per-cell values and value constraints are described by TableCell.

**Attributes**:

- `header` - Column heading shown to the user.
- `read_only` - True when the whole column shows fixed text the user
  cannot edit.

<a id="wizard_ui_bridge.arg_types.TableCell"></a>

## TableCell Objects

```python
@dataclass(frozen=True)
class TableCell()
```

Initial content and value constraints for one table cell.

A table question holds one TableCell per column in each row, so each
row of an editable column can offer its own finite value set. This
suits a table whose rows are different parameters that each accept
different values, such as one settings row per named option.

**Attributes**:

- `value` - The initial text shown in the cell. For a read-only column
  this is the fixed text. For an editable column it is the
  pre-filled value, or None for an empty cell.
- `choices` - The finite set of values this cell accepts, or None for
  free text. A graphical bridge can render choices as a
  drop-down.
- `nullable` - True when the user may leave the cell empty, which the
  table reports as None. False when an empty cell is not
  interpreted as None: with choices None an empty cell is
  an empty string the validation may or may not accept,
  and with choices given an empty editable cell is not yet
  a valid final value.

**Raises**:

- `TypeError` - choices is a str, see check_choices().
- `ValueError` - choices is given and repeats a choice, is empty while
  the cell is not nullable, or value is neither None nor
  one of choices.

<a id="wizard_ui_bridge.matrix_defs"></a>

# wizard\_ui\_bridge.matrix\_defs

Definitions of the request and validator types of a matrix form.

A matrix form asks a single context setting question on the top of the
screen, followed by a matrix of cells, and has a feed-back area for
messages from a partial validator. The cell types are defined in module
matrix_cell_defs.

The number of rows and columns may vary at run time between the minimum
and maximum dimensions of the request. Rows and columns with only labels
still count like any other row or column. Rows and columns are only
appended after the last row or column, and only the last row or column
is deleted, so the position of a remaining cell never changes.

Labels can be used to provide context at any position in the matrix.
There is no requirement for any position to have a label;
labels are optional and can be placed wherever needed.

Sometimes the client chooses a design with leading label rows
or columns that provide context for the rest of the matrix.
A minimum dimension larger than the number of leading label
rows or columns keeps those labels from being deleted.

<a id="wizard_ui_bridge.matrix_defs.CellPosition"></a>

## CellPosition Objects

```python
class CellPosition(NamedTuple)
```

The position of a cell in a matrix form, both indexes 0-based.

**Attributes**:

- `row` - The row index of the cell.
- `column` - The column index of the cell.

<a id="wizard_ui_bridge.matrix_defs.MatrixDimension"></a>

## MatrixDimension Objects

```python
@dataclass(frozen=True)
class MatrixDimension()
```

The number of rows and columns of a matrix form.

Label rows and label columns count like any other row or column.

**Attributes**:

- `rows` - The number of rows in the matrix.
- `columns` - The number of columns in the matrix.

<a id="wizard_ui_bridge.matrix_defs.MatrixDimensions"></a>

## MatrixDimensions Objects

```python
@dataclass(frozen=True)
class MatrixDimensions()
```

The minimum, maximum and default dimensions of a matrix form.

When min and max are equal the matrix has a fixed shape, which
MatrixDimensions.fixed(rows, columns) builds directly. Otherwise the
user may append or delete the last row or column within the bounds.
An appended row or column normally shows cells the MatrixCellSpec
already gives for its position; see MatrixCellSpec for when a cell
is repeated instead.

**Attributes**:

- `min` - The minimum dimensions of the matrix.
- `max` - The maximum dimensions of the matrix.
- `default` - The default dimensions of the matrix.
  What is first shown before the user resizes the matrix.

<a id="wizard_ui_bridge.matrix_defs.MatrixDimensions.fixed"></a>

#### fixed

```python
@classmethod
def fixed(cls, rows: int, columns: int) -> Self
```

Return the dimensions of a matrix the user cannot resize.

The minimum, maximum and default dimensions are all rows x columns.

<a id="wizard_ui_bridge.matrix_defs.PartMatrixValidationRes"></a>

## PartMatrixValidationRes Objects

```python
class PartMatrixValidationRes(NamedTuple)
```

Result of validating a partly filled matrix form.

**Attributes**:

- `is_valid` - True when the form is valid, False when it is not valid.
- `message` - A message to be displayed to the user, explaining why the
  form is not valid. Empty string when the form is valid.
- `disable_cells` - A tuple of positions that should be disabled in the
  matrix, because what has been filled in so far makes
  these cells irrelevant. For example if output format
  is set to some binary format, then the cell(s) that
  ask for character encoding can be disabled, because
  they are irrelevant for the chosen output format.
  Each result replaces the disabled cells of the
  previous one. Actually disabling these cells is not
  strictly necessary, but it is a good user experience
  to do so.
- `prefill_values` - Values the validator asks the bridge to place into
  other cells' inputs, as a tuple of
  (cell_position, value) pairs. Each value must match
  the answer type of the cell in that position. A bridge
  applies each request during live editing as if the
  user had typed the value; setting a value equal to
  the one already there is a no-op, so a validator
  that emits a stable value does not loop. The validator
  owns idempotency: it should emit a prefill only when
  it means to fill or overwrite the target. A prefill
  aimed at the cell that just changed is ignored, so
  writing back never fights the user's current edit.
  A prefill aimed at a disabled cell is still applied,
  so the value shows in the greyed cell and takes effect
  if the cell is later enabled. A cell position outside
  the matrix, a label cell, or a value whose type does
  not match the cell, raises an exception, since all
  are validator bugs. A choice or multi-choice value not
  among the cell's choices, and any prefill of a
  sensitive cell, are ignored. prefill_values is a
  live-editing convenience only and is ignored when the
  form is submitted, so an application must still apply
  the same default on submit.

<a id="wizard_ui_bridge.matrix_defs.MatrixConsoleQuestion"></a>

## MatrixConsoleQuestion Objects

```python
class MatrixConsoleQuestion(NamedTuple)
```

How to ask for cells in a matrix form in a console.

The matrix form is not well-suited for console input, so this class
provides guidance on how to ask for cells in a console environment,
where the cells are asked one at a time. The question of each cell
names it by the parts that are switched on below, in the order row
label, column label and CellNamer name, joined with ' / ', such as
'Alice / Mon'. When no part is switched on, or all of them are
empty, the cell is named as by matrix_helpers.cell_name().

**Attributes**:

- `use_help_text` - Whether to display the help text for each cell
  when asking for input in the console without requiring
  the user to explicitly request help. If this is True,
  the help text should be displayed immediately before
  expecting input for that cell. If this is False, the help text
  should only be displayed in response to an explicit request
  from the user, which is the answer ':?' on the console.
- `show_horizontal_label` - If this is True, the label closest to
  the left of the cell asked for in the same row is displayed
  for each cell asked for in the console, or the 1-based row
  number, as in 'Row 2', when the row has no such label.
  If this is False, the horizontal label should not be displayed.
- `show_vertical_label` - If this is True, the label closest above
  the cell asked for in the same column is displayed for each
  cell asked for in the console, or the 1-based column number,
  as in 'Column 3', when the column has no such label.
  If this is False, the vertical label should not be displayed.
- `row_order` - If this is True, the cells should be asked for in
  row-major order, meaning that all cells in a row are asked for
  before moving on to the next row. If False, column-major order
  should be used, meaning that all cells in a column are asked for
  before moving on to the next column.
- `use_cell_namer` - If this is True and the request has a cell_namer,
  the name it gives is displayed for each cell asked for in the
  console, after any labels. An empty name is left out. If this
  is False, the cell_namer is only used in the messages the
  bridge writes itself.

<a id="wizard_ui_bridge.matrix_defs.MatrixRequest"></a>

## MatrixRequest Objects

```python
class MatrixRequest(NamedTuple)
```

Request for a matrix form.

**Attributes**:

- `long_question` - The main question or instruction to display above the
  matrix form. It may be a long string that the UI bridge is
  responsible for wrapping and displaying nicely.
- `ask_cells` - The specification for the cells in the matrix form.
- `dimensions` - The minimum, maximum and default dimensions of the matrix.
- `console_question` - How a console bridge asks for the cells.
- `partial_validator` - Optional callback for early per-cell feedback.
- `cell_namer` - Optional callback naming a cell in the messages the
  bridge writes itself, see CellNamer.

<a id="wizard_ui_bridge.form_helpers"></a>

# wizard\_ui\_bridge.form\_helpers

Helpers shared by the WizardUiBridge form and matrix form questions.

Every Ask*Field of a form derives from the Ask*Cell of a matrix form, so
the helpers that only need what a field and a cell have in common take a
cell, and serve both questions.

<a id="wizard_ui_bridge.form_helpers.live_validator_of"></a>

#### live\_validator\_of

```python
def live_validator_of(
    partial_validator: Optional[PartialFormValidator],
    live_validator: Optional[LiveFormValidator]
) -> Optional[LiveFormValidator]
```

Return the validator a caller of ask_form() gave, as a live one.

ask_form() takes the deprecated partial_validator next to its
replacement live_validator until version 2.0, when partial_validator
and this function will be removed. A bridge that overrides ask_form()
calls this first. The deprecated partial_validator issues a
DeprecationWarning, pointing at the caller of ask_form(), and is
wrapped so that it gets the index 0 where a live validator gets None,
as if row 0 had changed. Raises TypeError when both are given.

<a id="wizard_ui_bridge.form_helpers.nullable_choice"></a>

#### nullable\_choice

```python
def nullable_choice(field: AskField) -> bool
```

Return whether field is a nullable choice field.

The base WizardUiBridge.supports_form_field() rejects such a field,
since a bridge written before ask_choice() took nullable cannot ask
one. Each bridge in this package supports it.

<a id="wizard_ui_bridge.form_helpers.unanswered_value"></a>

#### unanswered\_value

```python
def unanswered_value(cell: AskCell) -> Optional[PrefillValueType]
```

Return the value of an input that fails its own check.

Such an input reads as not answered: an empty list for a
multi-choice, whose answer always holds a list, and None otherwise.

<a id="wizard_ui_bridge.form_helpers.initial_answer"></a>

#### initial\_answer

```python
def initial_answer(field: AskCell) -> AnswerCell
```

Return the starting answer for a field or input cell.

The value is the field's start value, else its default, or the empty
or not-yet-answered state when the field has neither. A choice field
with neither starts as None, which tells a live or partial validator
the choice is not answered yet; a bridge must not leave that None in a
submitted form.
A form field gets its Answer*Field and a matrix cell its Answer*Cell.
A label cell has no answer and must not be passed.

<a id="wizard_ui_bridge.form_helpers.answer_of"></a>

#### answer\_of

```python
def answer_of(ask: AskCell, value: Optional[PrefillValueType]) -> AnswerCell
```

Return the answer holding value for a form field or an input cell.

A form field gets its Answer*Field and a matrix cell its Answer*Cell,
so a bridge reads a field and a cell the same way. value must have
the answer type of ask (see PrefillValueType), where an integer is
accepted for a float, a list of str is needed for a multi-choice, a
bool for a yes/no, and None is accepted wherever the answer value is
Optional. A label cell has no answer and must not be passed.

<a id="wizard_ui_bridge.form_helpers.valid_prefills"></a>

#### valid\_prefills

```python
def valid_prefills(
        fields: Sequence[AskField], changed: Optional[int],
        prefill_values: PrefillValues
) -> Iterator[tuple[int, PrefillValueType]]
```

Yield the prefill requests a bridge should apply, validated.

Each yielded (index, value) pair is ready to place into the row's
input. A prefill aimed at the changed row is skipped, so writing back
never fights the user's current edit; with changed None no row is
skipped. A row index outside the form
raises IndexError and a value whose Python type does not match the
field raises TypeError, since both are validator bugs. A choice value
not among the field's choices, any prefill of a sensitive text field,
and a multi-choice value with no valid member, are dropped instead, so
a portable validator stays safe. A multi-choice value keeps only its
members that are valid choices.

<a id="wizard_ui_bridge.form_helpers.prefill_value"></a>

#### prefill\_value

```python
def prefill_value(cell: AskCell, value: PrefillValueType,
                  where: str) -> Optional[PrefillValueType]
```

Return the value to apply for a prefill, or None to drop it.

cell is the input field or cell the prefill is aimed at, and where
names its place, such as 'row 2', in the error message. The rules are
those of valid_prefills(). Raises TypeError when value's Python type
does not match cell.

<a id="wizard_ui_bridge.form_helpers.prefilled_field"></a>

#### prefilled\_field

```python
def prefilled_field(field: AskCell,
                    prefill: Optional[PrefillValueType]) -> AskCell
```

Return a form field or input cell that starts with prefill.

The console bridge asks a field or cell with a prefill, or with the
answer the user gave before stepping back to it, as its start_value.
Unlike a default, a start value keeps nullable, so the user can still
empty the answer. A prefill of None starts the field with its
default, which is empty for a nullable field. A prefill that cannot
serve as a valid start value, such as an integer or date outside the
field's bounds or a multi-choice selection of more than max_select
choices, is ignored so the field keeps its own start. The prefill
has already been checked against the field type by valid_prefills()
or matrix_helpers.valid_cell_prefills(), or is an earlier answer. A
label cell must not be passed.

<a id="wizard_ui_bridge.form_helpers.kept_secret"></a>

#### kept\_secret

```python
def kept_secret(
        cell: AskCell, earlier: Optional[PrefillValueType],
        value: Optional[PrefillValueType]) -> Optional[PrefillValueType]
```

Return the answer of a cell asked again, keeping an earlier secret.

A sensitive text cell cannot start with the answer the user gave it
before stepping back, so an empty answer keeps that earlier answer
instead of erasing it. Any other answer is returned as it is.

<a id="wizard_ui_bridge.form_helpers.typed_prefill"></a>

#### typed\_prefill

```python
def typed_prefill(field: AskCell,
                  value: PrefillValueType) -> Optional[PrefillValueType]
```

Return the answer value a prefill gives, as if the user typed it.

A prefill that cannot serve as a valid start value, see
prefilled_field(), fails the field's own check, so like such typed
input it reads as not answered, see unanswered_value().

<a id="wizard_ui_bridge.bridge"></a>

# wizard\_ui\_bridge.bridge

User interface bridge for a wizard asking a user questions.

This module defines the abstract bridge between the wizard and a user
interface, the navigation requests a bridge raises to steer wizard flow,
and the column and cell descriptors used by table questions. Concrete
console and graphical bridges derive from WizardUiBridge.

An application that drives the wizard is responsible for implementing
the typed ask methods of its bridge, together with show(). A concrete
bridge implements ask_text(), ask_choice(), ask_multi() and ask_yes_no();
ask_path() has a permanent base implementation that a bridge may override
for a native file or directory picker.

A GUI, textual, curses or web application should override ask_form() and
ask_matrix_form() to show the whole form or matrix at once, so the user sees
every question together and answers them in any order. The base
implementations are permanent and suitable for a console text interface.
The permanent base ask_table() asks the table through ask_matrix_form(),
so a bridge gets a table question shown the way it shows a matrix form.

A GUI, textual, curses or web application should also override ask_path() to
provide a native file or directory picker. The base implementation asks for
text and validates the path.

<a id="wizard_ui_bridge.bridge.WizardUiBridge"></a>

## WizardUiBridge Objects

```python
class WizardUiBridge()
```

Bridge between the wizard and the user interface.

This is an abstract base class for a bridge between the wizard and
the user interface. Provide concrete classes of this bridge to allow
the wizard to use a console text user interface or a graphical user
interface.

A concrete bridge implements ask_text(), ask_choice(), ask_multi(),
ask_yes_no() and show(). It may override ask_path() for a native file
or directory picker; otherwise the base implementation asks for text
and validates the path. It may override ask_form() and
ask_matrix_form() to show the whole form or matrix at once, so the
user sees every question together and answers them in any order.
Overriding ask_form(), ask_matrix_form() and ask_path() is strongly
recommended for a GUI, textual, curses or web application. The base
ask_table() asks through ask_matrix_form(), so a bridge only overrides
ask_table() for a table widget of its own.

Any ask method may raise a WizardNavigation subclass to request back,
cancel-level or abort instead of returning an answer.

Every typed ask method and ask_table() take a keyword-only help_text,
which a console bridge shows when the user asks for help. A GUI
bridge that overrides ask_form() and ask_matrix_form() may ignore it.
The base class calls an ask method of a derived bridge that lacks the
help_text parameter without it, and issues a DeprecationWarning, so
an older bridge keeps working until it is updated.

The typed ask methods also take a keyword-only start_value, the value
the question starts with, separate from the default that an empty
answer gives (see Start value in wizard_ui_bridge.matrix_cell_defs).
A path question takes it in its PathAskOptions. The base class calls
a typed ask method of a derived bridge that lacks start_value with
the start value as the default instead, not nullable, and issues a
DeprecationWarning; the user then cannot empty the answer.

ask_form() and ask_form_w_fake() take the validator of the form as
live_validator. The older partial_validator is deprecated and will
be removed in version 2.0. A bridge that overrides ask_form() should
accept both, and turn them into one validator with
wizard_ui_bridge.form_helpers.live_validator_of(). ask_form_w_fake()
passes a live validator as partial_validator to an ask_form() override
that lacks live_validator, and issues a DeprecationWarning.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_text"></a>

#### ask\_text

```python
def ask_text(question: str,
             re_ask_reason: Optional[str] = None,
             nullable: bool = False,
             *,
             default: Optional[str] = None,
             sensitive: bool = False,
             start_value: Optional[str] = None,
             help_text: Optional[str] = None) -> Optional[str]
```

Ask a free-text question and return the entered text.

The application is responsible for implementing this method with
a real text-entry control. The base class has no implementation.

**Arguments**:

- `question` - The question to ask the user.
- `re_ask_reason` - The reason for re-asking the question, for
  instance that the user's answer was invalid.
- `nullable` - When True an empty answer is reported as None.
  When False an empty answer with no default is the
  empty string.
- `default` - The value returned by an empty answer, or None for
  no default. Not allowed together with nullable.
- `sensitive` - True when the bridge must avoid echoing the
  entered text, such as for passwords. Neither a
  default nor a start_value is allowed for a
  sensitive question.
- `start_value` - The text the question starts with, or None to
  start with the default. The user may keep it,
  change it or empty it, and an emptied answer
  gives what an empty answer gives, so it may be
  combined with nullable. A console bridge shows
  it as the answer Enter keeps and offers ':e' to
  empty it.
- `help_text` - A help text for the question, or None for no help.
  A console bridge shows it when the user asks for
  help. A GUI bridge that overrides ask_form() and
  ask_matrix_form() may ignore it.
  

**Returns**:

  The entered or kept text, default for an empty answer with a
  default, or None for an empty answer when nullable.

**Raises**:

- `ValueError` - default is given together with sensitive or
  nullable, or start_value together with sensitive.
- `NotImplementedError` - The bridge does not implement ask_text().
- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_int"></a>

#### ask\_int

```python
def ask_int(question: str,
            re_ask_reason: Optional[str] = None,
            *,
            nullable: bool = False,
            min_value: Optional[int] = None,
            max_value: Optional[int] = None,
            default: Optional[int] = None,
            start_value: Optional[int] = None,
            help_text: Optional[str] = None) -> Optional[int]
```

Ask for an integer, optionally within inclusive bounds.

The base implementation uses ask_text() and re-asks until the
answer is empty when allowed or parses as an integer in range. A
derived bridge may override it with a direct numeric control.

**Arguments**:

- `question` - The question to ask the user.
- `re_ask_reason` - The reason for re-asking the question, for
  instance that the user's answer was invalid.
- `nullable` - When True an empty answer is reported as None.
  When False an empty answer with no default will be
  re-asked until a valid answer is entered.
- `min_value` - The minimum allowed value, or None for no lower bound.
  The min value is inclusive.
- `max_value` - The maximum allowed value, or None for no upper bound.
  The max value is inclusive.
- `default` - The value returned by an empty answer, or None for
  no default. Not allowed together with nullable.
- `start_value` - The value the question starts with, or None to
  start with the default, as for ask_text(). It
  must lie within the bounds.
- `help_text` - A help text for the question, or None for no help.
  A console bridge shows it when the user asks for
  help. A GUI bridge that overrides ask_form() and
  ask_matrix_form() may ignore it.
  

**Returns**:

  The entered or kept integer, default for an empty answer with
  a default, or None for an empty answer when nullable.

**Raises**:

- `ValueError` - min_value exceeds max_value, default or
  start_value is outside the bounds, or default is
  given together with nullable.
- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_path"></a>

#### ask\_path

```python
def ask_path(question: str,
             re_ask_reason: Optional[str] = None,
             *,
             options: Optional[PathAskOptions] = None,
             help_text: Optional[str] = None) -> Optional[Path]
```

Ask a question for a path and return the accepted path.

A derived bridge may override this method to provide a native file
or directory picker. The base implementation is permanent and
asks for text through ask_text(), then validates the answer.

**Arguments**:

- `question` - The question to ask the user.
- `re_ask_reason` - The reason for re-asking the question.
- `options` - Path options, including the default and start_value.
  None only rejects existing directories.
- `help_text` - A help text for the question, or None for no help.
  A console bridge shows it when the user asks for
  help. A GUI bridge that overrides ask_form() and
  ask_matrix_form() may ignore it.
  

**Returns**:

  The accepted path, a default path, or None when nullable.
  PathAskOptions does not allow both a default and nullable.

**Raises**:

- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_yes_no"></a>

#### ask\_yes\_no

```python
def ask_yes_no(question: str,
               default: bool,
               re_ask_reason: Optional[str] = None,
               *,
               start_value: Optional[bool] = None,
               help_text: Optional[str] = None) -> bool
```

Ask a yes/no question and return the chosen boolean.

Yes/no questions are asked through this method, and the
application is responsible for implementing it with a real yes/no
interface, such as a pair of yes and no buttons in a graphical
bridge or a y/n prompt in a console bridge. The base class has no
implementation.

**Arguments**:

- `question` - The yes/no question to ask.
- `default` - The value to use when the user makes no explicit
  choice.
- `re_ask_reason` - The reason for re-asking the question, for
  instance that the user's answer was invalid.
- `start_value` - The value the question starts with, or None to
  start with the default. A console bridge shows
  it as the answer Enter keeps and offers ':e' for
  the default.
- `help_text` - A help text for the question, or None for no help.
  A console bridge shows it when the user asks for
  help. A GUI bridge that overrides ask_form() and
  ask_matrix_form() may ignore it.
  

**Returns**:

  The user's choice as a boolean.

**Raises**:

- `NotImplementedError` - The bridge does not implement ask_yes_no().
- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_choice"></a>

#### ask\_choice

```python
def ask_choice(question: str,
               *,
               choices: Sequence[str],
               default: Optional[str] = None,
               re_ask_reason: Optional[str] = None,
               nullable: bool = False,
               start_value: Optional[str] = None,
               help_text: Optional[str] = None) -> Optional[str]
```

Ask the user to pick exactly one of choices and return it.

The return value is one of choices, or None for no choice when
nullable. An empty answer selects default, so default must name
one of choices; when default is None an empty answer counts as no
choice, which is None when nullable and is re-asked otherwise.
The overloads type the result as str when nullable is left out
or False, so existing callers need no None check.

The application is responsible for implementing this method with
a real single-choice control, such as a drop-down or a set of
radio buttons in a graphical bridge, that offers an explicit
empty entry when nullable. A derived bridge repeats the two
overloads on its override. The base class has no implementation.

**Arguments**:

- `question` - The question to ask the user.
- `choices` - The choices to offer, in display order.
- `default` - The choice selected by an empty answer, or None to
  require an explicit choice. Not allowed together
  with nullable.
- `re_ask_reason` - The reason for re-asking, shown before the
  first question when not None.
- `nullable` - When True the user may select no choice, which is
  reported as None.
- `start_value` - The choice the question starts with, or None to
  start with the default. It must be one of
  choices. An emptied answer gives what an empty
  answer gives, so it may be combined with
  nullable. A console bridge shows it as the
  answer Enter keeps and offers ':e' to empty it.
- `help_text` - A help text for the question, or None for no help.
  A console bridge shows it when the user asks for
  help. A GUI bridge that overrides ask_form() and
  ask_matrix_form() may ignore it.
  

**Returns**:

  The chosen value, one of choices, or None for no choice when
  nullable.

**Raises**:

- `ValueError` - default or start_value is not one of choices,
  or default is given together with nullable. A
  bridge checks this with
  arg_types.check_choice_args().
- `NotImplementedError` - The bridge does not implement ask_choice().
- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_multi"></a>

#### ask\_multi

```python
def ask_multi(question: str,
              *,
              choices: Sequence[str],
              default: Optional[Sequence[str]] = None,
              min_select: int = 0,
              max_select: Optional[int] = None,
              re_ask_reason: Optional[str] = None,
              start_value: Optional[Sequence[str]] = None,
              help_text: Optional[str] = None) -> list[str]
```

Ask the user to pick several of choices and return them.

The result holds the chosen values in the order of choices, with
a count between min_select and max_select; max_select None means
no upper bound, and 0 <= min_select <= max_select <= len(choices).
An empty answer selects default, or selects nothing when default
is None. A default names distinct choices, at most max_select of
them, but may name fewer than min_select so that the user makes
the rest of the selection deliberately.

The application is responsible for implementing this method with
a real multi-selection control, such as a list of check boxes or
a multi-select list in a graphical bridge. The base class has no
implementation.

**Arguments**:

- `question` - The question to ask the user.
- `choices` - The choices to offer, in display order.
- `default` - The values pre-selected by an empty answer, or None.
- `min_select` - The smallest acceptable number of choices.
- `max_select` - The largest acceptable number of choices, or None
  for no upper bound.
- `re_ask_reason` - The reason for re-asking, shown before the
  first question when not None.
- `start_value` - The values selected when the question starts,
  or None to start with the default. It follows
  the rules of a default. Emptying the selection
  selects nothing, not the default. A console
  bridge shows it as the answer Enter keeps and
  offers ':e' to select nothing.
- `help_text` - A help text for the question, or None for no help.
  A console bridge shows it when the user asks for
  help. A GUI bridge that overrides ask_form() and
  ask_matrix_form() may ignore it.
  

**Returns**:

  The chosen values, each one of choices, in choices order.

**Raises**:

- `ValueError` - The bounds cannot be satisfied, or default or
  start_value names a value that is not a choice,
  names a choice twice or names more than
  max_select choices. A
  bridge checks this with
  arg_types.check_multi_args().
- `NotImplementedError` - The bridge does not implement ask_multi().
- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_table"></a>

#### ask\_table

```python
def ask_table(columns: Sequence[TableColumn],
              cells: list[list[TableCell]],
              question: str,
              *,
              re_ask_reason: Optional[str] = None,
              partial_check: Optional[PartialCheck] = None,
              min_rows: Optional[int] = None,
              max_rows: Optional[int] = None,
              help_text: Optional[str] = None) -> list[list[Optional[str]]]
```

Ask the user to fill in a table and return its cells.

The bridge shows a table whose columns are described by columns
and whose rows start from cells. Each row in cells holds one
TableCell per column. Read-only columns show the fixed text in
each cell, such as a column of parameter names, while editable
columns show pre-filled or empty values the user may change.

The base implementation is permanent. It asks the table as a
matrix form with ask_matrix_form(), so a bridge that shows a
matrix form shows a table the same way. Row 0 of the matrix is a
header row of bold labels with the column headers, and each table
row is the matrix row below it. A read-only cell is a label, and
an editable cell is a text cell, or a choice cell when it has
choices, with help_text as its help text, its value as its
start_value and the nullable of its TableCell. Each row the user
adds below the starting rows is built from the cells shared by
every starting row, as bridge_helpers.new_row_template() does,
with every column editable. A starting row the user deletes and
adds again comes back as that starting row, with its read-only
cells and its start values, since a matrix builds each row from
its place in the cell specification. A console names each cell by the
read-only texts of its row and its column header. A bridge may
override this method to show its own table widget, and the
helpers in wizard_ui_bridge.bridge_helpers fill a table one cell
at a time for a bridge that asks one question at a time.

How an empty editable cell is reported follows its TableCell: a
nullable cell reports None, a free-text cell reports an empty
string, and a cell with choices treats empty as not yet a valid
value. A pre-filled cell starts with its value, and the user may
keep it, change it or empty it.

When partial_check is given, the bridge calls it after the user
changes a cell, passing the whole table as it currently stands
and the (row, column) position of the changed cell, both 0-based.
The callback returns (accepted, message); the bridge uses message
to give early feedback. The callback must tolerate empty or partly
filled cells. A bridge should, where its user interface makes it
reasonable, refuse to accept the table while the check rejects a
cell the user has changed, but the caller must not rely on that:
a bridge may only show the message, so the wizard must validate
the final table. In the base implementation the partial validator
of ask_matrix_form() checks the changed cell first, then the other
cells the user has changed, and gives the message of the first
cell rejected, prefixed with its cell name when it is not the
changed cell. A cell the user has not changed is not checked. So
a bridge whose ask_matrix_form() refuses an invalid matrix refuses
the table too, while the base console ask_matrix_form() only shows
the message.

**Arguments**:

- `columns` - Description of each column, in left-to-right order.
- `cells` - Starting rows, each a list of one TableCell per column.
- `question` - The question or instruction shown above the table.
- `re_ask_reason` - The reason for re-asking, for instance that a
  value failed validation.
- `partial_check` - Optional callback for early per-cell feedback.
  It receives the current table and the changed
  (row, column) position and returns an accepted
  flag and a message.
- `min_rows` - Minimum number of rows the user must leave in the
  table, or None when rows are fixed to the rows in
  cells. A variable number of rows requires both
  min_rows and max_rows to be non-None, and
  0 <= min_rows <= len(cells) <= max_rows.
- `max_rows` - Maximum number of rows the user may add the table
  to, or None when rows are fixed to the rows in
  cells. A variable number of rows requires both
  min_rows and max_rows to be non-None.
- `help_text` - A help text for the question, or None for no help.
  A console bridge shows it when the user asks for
  help. A GUI bridge that overrides ask_form() and
  ask_matrix_form() may ignore it.
  

**Returns**:

  The complete table as rows of cells, including the read-only
  columns, with one cell per column in each row. Each cell is
  the final string the user left; an empty cell is None when
  nullable or when it has choices, and an empty string for free
  text otherwise.

**Raises**:

- `ValueError` - A row of cells does not hold one cell per column,
  or a variable number of rows breaks
  0 <= min_rows <= len(cells) <= max_rows.
- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_form"></a>

#### ask\_form

```python
def ask_form(
        long_question: str,
        ask_fields: AskFields,
        *,
        re_ask_reason: Optional[str] = None,
        partial_validator: Optional[PartialFormValidator] = None,
        live_validator: Optional[LiveFormValidator] = None) -> AnswerFields
```

Ask the user to fill in a form and return the answers.

The bridge shows a form whose fields are described by ask_fields.
The base implementation is permanent and suitable for a console
text interface: it shows long_question, then asks each field in
turn with the typed ask methods ask_text(), ask_int(),
ask_yes_no(), ask_path(), ask_choice() and ask_multi(), and
returns one AnswerField per field in the same order. A field's
help text is shown before the field is asked, and is also passed
as help_text, so a console user can ask to see it again.

Any serious application or library using GUI, textual, curses or
web interfaces should override this method to show the whole form
at once, so the user sees every question together and answers them
in any order. In such an implementation ask_form is typically a
dialog or form window with long_question and re_ask_reason shown
above a grid with two columns: the left column a label with the
field's short question, and the right column an input widget.

See wizard_ui_bridge.form_defs for the AskFields, and the
description of how each field type is typically implemented in a GUI
or textual interface.

When live_validator is given, the base implementation calls it
first for the whole form, with None, without showing its message,
and then after each field is answered, passing the current answers
and the index of the field just answered. It shows the returned
message and skips asking the fields listed in disable_row_idxs,
which keep their current answer: the latest answer or prefill,
else their start value, default or not-yet-answered value. Each
prefill is applied to the answers at once, as if the user had
typed it, also to a disabled field, and is the start value of its
field when that field is asked. WizardBack steps to the previous asked
field, which starts with the answer the user gave it (a sensitive
field keeps it on an empty answer); from the
first field it propagates so the wizard steps to the previous
question.

The verdict of live_validator is advisory to the caller. A bridge
that overrides this method should call it with None when the form
is first shown, to find the rows that start disabled and any
prefills, but show its message only once the user has changed the
form or tried to submit it. It should, where its user interface
makes it reasonable, refuse to accept the form while the verdict
is not valid, but the caller must not rely on that: the base
implementation only shows the message, so the wizard must validate
the final answers.

**Arguments**:

- `long_question` - The main question or instruction to the user,
  typically shown above the form. It may be long
  string that the UI bridge is responsible for
  wrapping and displaying nicely.
- `ask_fields` - Description of each field in the form.
- `re_ask_reason` - The reason for re-asking, for instance how a
  value failed validation.
- `partial_validator` - Deprecated, use live_validator. It will be
  removed in version 2.0. It is called as
  live_validator, but with 0 in place of None.
- `live_validator` - Optional callback for live feedback on the
  partly filled form. It receives the current
  answers and the changed field index, or None
  when no field has changed yet, and returns a
  PartFormValidationResult.
  

**Returns**:

  One AnswerField per AskField, in the order of ask_fields.

**Raises**:

- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.
- `TypeError` - Both partial_validator and live_validator are given.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.supports_form_field"></a>

#### supports\_form\_field

```python
def supports_form_field(field: AskField) -> bool
```

Return True when the bridge can show the given form field.

A bridge that overrides ask_form() may not yet support all
the AskField types. This method returns True when the bridge can
show the given field, and False when it cannot. The base implementation
returns True only for the field types that oldest form bridges support,
so a bridge that overrides ask_form() should override this method as
well. The base implementation returns False for a nullable choice
field, since a bridge written before ask_choice() took nullable
cannot ask one; a bridge whose ask_choice() supports nullable
overrides this method to accept it.

**Arguments**:

- `field` - The form field to check.

**Returns**:

  True if the bridge can show the field, False otherwise.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_form_w_fake"></a>

#### ask\_form\_w\_fake

```python
def ask_form_w_fake(
        long_question: str,
        ask_fields: AskFields,
        *,
        re_ask_reason: Optional[str] = None,
        partial_validator: Optional[PartialFormValidator] = None,
        live_validator: Optional[LiveFormValidator] = None) -> AnswerFields
```

Ask the user to fill in a form faking unsupported field types.

This is a temporary migration aid for a wizard that uses field types
the bridge does not yet support. It replaces each unsupported field
with a supported field that asks the question and inserts a partial
form validator that guides the answer to something that can be
converted to the unsupported field type. ask_form() is then called
with the modified fields and validator, and the answers are converted
back to the original field types before returning.

**Arguments**:

- `long_question` - The main question or instruction to the user,
  typically shown above the form. It may be long
  string that the UI bridge is responsible for
  wrapping and displaying nicely.
- `ask_fields` - Description of each field in the form.
- `re_ask_reason` - The reason for re-asking, for instance how a
  value failed validation.
- `partial_validator` - Deprecated, use live_validator. It will be
  removed in version 2.0. It is called as
  live_validator, but with 0 in place of None.
- `live_validator` - Optional callback for live feedback on the
  partly filled form. It receives the current
  answers and the changed field index, or None
  when no field has changed yet, and returns a
  PartFormValidationResult.
  

**Returns**:

  One AnswerField per AskField, in the order of ask_fields.

**Raises**:

- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.
- `RuntimeError` - The bridge cannot show any field type that would
  allow the requested field types to be faked, so
  the form cannot be shown at all.
- `TypeError` - Both partial_validator and live_validator are given.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_matrix_form"></a>

#### ask\_matrix\_form

```python
def ask_matrix_form(request: MatrixRequest,
                    *,
                    re_ask_reason: Optional[str] = None) -> AnswerCells
```

Ask the user to fill in values in the cells of a matrix form.

The bridge shows a matrix shaped form whose cells are described
by request.ask_cells, in the shape request.dimensions.default.
When the minimum and maximum dimensions differ, the user may
append or delete the last row or column within those bounds.

The base implementation is permanent and suitable for a console
text interface. It shows request.long_question and re_ask_reason,
then asks each enabled input cell in turn with the typed ask
methods, in the order and with the cell names that
request.console_question gives. When the matrix may be resized,
ask_choice() offers to append or delete the last row or column:
at the end of the matrix, where an empty answer is done, and when
the number of cells in a line may change, also after the first
row (or column, in column order) with input cells, so the user
can set the width before the other rows are asked. An appended
row or column asks its new cells at once. Each cell is asked with
its help text as help_text, and the resize menu with a help text
that explains its actions; the help text of a cell is also shown
before the cell is asked when request.console_question has
use_help_text set. WizardBack steps back to the previously asked
cell, and from the first cell propagates so the wizard steps to
the previous question.

In the base implementation the partial validator is called first
for the whole matrix, then after each cell is answered and after
each change of shape. Its message is shown when the matrix is not
valid, its disabled cells are skipped and keep their answers, and
each prefill is applied to the answers at once, as if the user had
typed it, also to a disabled cell, and is the start value of its
cell when that cell is asked. A cell asked again after WizardBack
starts with the answer the user gave it. The message is advisory
only: the matrix is returned even when it is not valid, so the
wizard must check the answers.

Any serious application or library using GUI, textual, curses or
web interfaces should override this method to show the whole matrix
form at once, so the user sees all the cells together and answers them
in any order. In such an implementation ask_matrix_form is typically a
window with request.long_question and re_ask_reason shown above a
grid of rows x columns cells, where each cell shows the AskCell at
its position. The window also has a feed-back area for messages
from request.partial_validator, and for the bridge's own messages
about a single cell, which name the cell with request.cell_namer
or its labels (see wizard_ui_bridge.matrix_helpers). The partial
validator is called when the matrix is first shown, to find the
cells that start disabled, but its message is only shown once
the user has changed the matrix or tried to submit it. Such an
implementation should, where its user interface makes it
reasonable, refuse to submit the matrix while the partial
validator finds it not valid. The caller must not rely on that,
since the base implementation returns an invalid matrix too.

See wizard_ui_bridge.matrix_cell_defs for the cell types and
wizard_ui_bridge.matrix_defs for the request and its validator.

**Arguments**:

- `request` - The MatrixRequest object containing all the details for
  the matrix form.
- `re_ask_reason` - The reason for re-asking, for instance how a
  value failed validation.
  

**Returns**:

  The answers in the final shape of the matrix, one row per
  matrix row: an AnswerCell for each input cell, and None for
  each label cell (AskLabelCell).
  

**Raises**:

- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.error_file"></a>

#### error\_file

```python
def error_file() -> TextIO
```

Return the stream used for validation diagnostics.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.show"></a>

#### show

```python
def show(message: str) -> None
```

Show a message to the user.

If implementing a graphical user interface, this method should
display the message in a dialog or a message box. If implementing
a console text user interface, this method should print the
message to the console.

**Arguments**:

- `message` - The message to show the user.

<a id="wizard_ui_bridge.factory"></a>

# wizard\_ui\_bridge.factory

Factory selecting a text-mode user interface bridge.

The wizard talks to the user through a WizardUiBridge. This factory
returns a Textual full-screen bridge when Textual is installed and the
streams are a real terminal, and falls back to the console bridge
otherwise, such as when output is redirected, when running under tests,
or where Textual is not available. The fallback keeps the library
importable and usable even if Textual has been uninstalled.

Textual is an optional dependency, installed with the extra
`wizard-ui-bridge[textual]`. The Textual bridge is therefore imported
only when it is about to be used, and asking for it without Textual
installed raises ImportError instead of degrading silently.

This factory chooses between text-mode bridges only. An application with
a graphical user interface constructs a graphical bridge itself instead:
WizardUiBridgeTk from the companion package wizard-tk-bridge for Tkinter,
or a bridge of its own for another toolkit.

<a id="wizard_ui_bridge.factory.textual_installed"></a>

#### textual\_installed

```python
def textual_installed() -> bool
```

Return whether the optional textual package is installed.

<a id="wizard_ui_bridge.factory.load_textual_bridge"></a>

#### load\_textual\_bridge

```python
def load_textual_bridge() -> type[WizardUiBridge]
```

Return the Textual bridge class, importing it on demand.

Textual is only imported here, so that a program that never asks
for the Textual bridge never pays for importing Textual. The
availability check keeps the missing-package case a clear
ImportError, while any other import error in the Textual bridge
itself is still reported as the error it is.

**Raises**:

- `ImportError` - If the optional textual package is not installed.

<a id="wizard_ui_bridge.factory.UiBridgeType"></a>

## UiBridgeType Objects

```python
class UiBridgeType(Enum)
```

Type of wizard user interface bridge.

AUTO: Auto-select the best bridge based on the environment.
      This will use Textual if it is installed and the streams
      are a terminal, else a console bridge.
TEXTUAL: Use the Textual bridge, even if it might fail.
CONSOLE: Use the console bridge, even if Textual could be used.

<a id="wizard_ui_bridge.factory.make_text_ui_bridge"></a>

#### make\_text\_ui\_bridge

```python
def make_text_ui_bridge(
        stdout_file: TextIO,
        stdin_file: TextIO,
        stderr_file: TextIO,
        bridge_type: UiBridgeType = UiBridgeType.AUTO) -> WizardUiBridge
```

Return a Textual bridge for a terminal, else a console bridge.

**Arguments**:

- `stdout_file` - Stream the console bridge prints to, also checked
  for being a terminal.
- `stdin_file` - Stream the console bridge reads from, also checked
  for being a terminal.
- `stderr_file` - Stream the console bridge prints errors to.
- `bridge_type` - Type of bridge to use. Defaults to AUTO.
  If AUTO, select the best bridge based on the environment.
  If TEXTUAL, use the Textual bridge that might fail.
  If CONSOLE, use the console bridge.
  

**Raises**:

- `ImportError` - If TEXTUAL is asked for but textual is not installed.
  

**Returns**:

  A Textual bridge when Textual is installed and both streams are
  a terminal, otherwise a console bridge.

<a id="wizard_ui_bridge._parse"></a>

# wizard\_ui\_bridge.\_parse

Text parsing and formatting for the typed form fields and cells.

The float, date, time, date-time and duration form fields and matrix
cells all need to turn user text into a typed value and a typed value
back into text. This module holds that shared conversion, together with
the human-readable hints and error messages, so the console form, the
Textual form and matrix form and the ask_form_w_fake() fallback all agree
on the accepted text. Every Ask*Field derives from its Ask*Cell, so each
function taking a cell takes a field too.

A duration is written as an optional day count and a clock part,
``<days> d <hours>:<minutes>:<seconds>``, where the seconds may carry a
decimal fraction, or as a single non-negative number of seconds. Dates,
times and date-times use the ISO 8601 forms accepted by the standard
library fromisoformat() parsers.

<a id="wizard_ui_bridge._parse.NEW_FIELD_TYPES"></a>

#### NEW\_FIELD\_TYPES

The typed form field classes added on top of the original six.

<a id="wizard_ui_bridge._parse.NEW_CELL_TYPES"></a>

#### NEW\_CELL\_TYPES

The typed cell classes, each the base of one of NEW_FIELD_TYPES.

<a id="wizard_ui_bridge._parse.parse_float"></a>

#### parse\_float

```python
def parse_float(text: str) -> Optional[float]
```

Return a finite float from text, or None when not a number.

<a id="wizard_ui_bridge._parse.parse_date"></a>

#### parse\_date

```python
def parse_date(text: str) -> Optional[date]
```

Return an ISO date from text, or None when not a valid date.

<a id="wizard_ui_bridge._parse.parse_time"></a>

#### parse\_time

```python
def parse_time(text: str) -> Optional[time]
```

Return an ISO time from text, or None when not a valid time.

A time of 24:00 is the same time of day as 00:00.

<a id="wizard_ui_bridge._parse.parse_datetime"></a>

#### parse\_datetime

```python
def parse_datetime(text: str) -> Optional[datetime]
```

Return an ISO date-time from text, or None when not valid.

A time of 24:00 is 00:00 of the next day.

<a id="wizard_ui_bridge._parse.parse_duration"></a>

#### parse\_duration

```python
def parse_duration(text: str) -> Optional[timedelta]
```

Return a duration from text, or None when it is not valid.

A lone non-negative number is read as a count of seconds; otherwise
the text must be ``<hours>:<minutes>:<seconds>`` with an optional
``<days> d`` prefix, and the seconds may carry a decimal fraction.

<a id="wizard_ui_bridge._parse.format_duration"></a>

#### format\_duration

```python
def format_duration(value: timedelta) -> str
```

Return a duration as ``<days> d HH:MM:SS`` with any fraction.

<a id="wizard_ui_bridge._parse.format_new_value"></a>

#### format\_new\_value

```python
def format_new_value(value: object) -> str
```

Return the text a typed value would round-trip from.

<a id="wizard_ui_bridge._parse.ordered_range_error"></a>

#### ordered\_range\_error

```python
def ordered_range_error(minimum: Optional[object],
                        maximum: Optional[object]) -> str
```

Return the message shown when a typed value is out of range.

<a id="wizard_ui_bridge._parse.ask_typed"></a>

#### ask\_typed

```python
def ask_typed(ask_text: _AskText, question: str, field: _TypedCell[_OrderedT],
              parse: Callable[[str], Optional[_OrderedT]],
              hint: str) -> Optional[_OrderedT]
```

Re-ask a typed field or cell through ask_text until it is usable.

The hint is shown after the question and repeated in the parse-error
message, so a console user learns the accepted text format. An empty
answer yields the field default, or None when the field is nullable.
The help text of the field is passed to ask_text as help_text, and
its start value, formatted as text, as start_value.

<a id="wizard_ui_bridge._parse.resolve_new"></a>

#### resolve\_new

```python
def resolve_new(
        field: AskCell, text: Optional[str]
) -> tuple[Optional[PrefillValueType], Optional[str]]
```

Return the typed value for a typed field's or cell's text, and error.

A None text is an empty nullable answer, which is valid and has no
value. Otherwise the text is parsed and range-checked for the field's
type; the error is the reason to re-ask when the value is not usable.

<a id="wizard_ui_bridge._parse.new_answer"></a>

#### new\_answer

```python
def new_answer(field: AskField, value: Optional[object]) -> AnswerField
```

Wrap a typed value in the answer matching a typed field.

<a id="wizard_ui_bridge._parse.field_hint"></a>

#### field\_hint

```python
def field_hint(field: AskCell) -> str
```

Return the format hint shown for a typed field or cell.

<a id="wizard_ui_bridge._parse.value_from_text"></a>

#### value\_from\_text

```python
def value_from_text(field: AskCell, text: str) -> Optional[PrefillValueType]
```

Return the typed value of a typed field or cell for widget text.

An empty text yields the field default, matching how the console form
treats an empty answer; a text of only whitespace is empty too. Other
text is parsed; unparsable or out-of-range text yields None, and the
caller reports the error.

<a id="wizard_ui_bridge._parse.error_from_text"></a>

#### error\_from\_text

```python
def error_from_text(field: AskCell, text: str) -> Optional[str]
```

Return the parse or range error of a typed field's or cell's text.

Empty text, or text of only whitespace, is accepted when the field is
nullable or has a default, and otherwise reports that a value is
required.

<a id="wizard_ui_bridge._parse.fake_field"></a>

#### fake\_field

```python
def fake_field(field: AskField) -> AskTextField
```

Return the text field used to fake an unsupported typed field.

It keeps the question, nullable, width hint, default and start value,
the last two as text, and adds the accepted format to the help.

<a id="wizard_ui_bridge._matrix_console"></a>

# wizard\_ui\_bridge.\_matrix\_console

Ask a matrix form one cell at a time, as a console does.

The base WizardUiBridge.ask_matrix_form() cannot show a grid, so it asks
each input cell in turn with the typed ask methods of the bridge, as the
MatrixConsoleQuestion of the request directs. The cells are walked line
by line: a line is a row in row order and a column in column order, and
an item is one cell of a line.

The walk is a queue of steps: a cell, a line that turns into its cells
when it is reached (so a line asked after the width changed gets the new
width), and a resize menu. When the matrix may be resized, ask_choice()
offers a menu at two points:

- after the first line with input cells, when the number of items may
  change, so the user can set the width before the other lines are
  asked and then fill each line completely, and
- at the end, to append or delete the last line or item, or be done.

An appended line or item asks its new input cells at once, before the
menu is offered again; cells of lines still waiting in the queue are
asked with those lines. Asked for help, a menu explains its actions.
WizardBack steps back to the previously asked
cell that can still be asked, also from a menu, and propagates from the
first cell. The cells passed on the way back are walked again, so a cell
skipped as disabled is asked if it is enabled by then, as in the base
WizardUiBridge.ask_form(). A cell asked again starts with the answer the
user gave it; a sensitive cell, which cannot show it, keeps it on an
empty answer.

A partial validator gets each answered cell, and the whole matrix after
a shape change; its message is shown when the matrix is not valid, its
disabled cells are skipped, and each prefill is applied to the answers
at once, as if the user had typed it, also to a disabled cell. It is the
start value of its cell when that cell is asked, so a nullable cell
stays nullable. The message is advisory only: the wizard checks the
returned answers.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix"></a>

## ConsoleMatrix Objects

```python
class ConsoleMatrix()
```

A matrix form asked one cell at a time through a bridge.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix.__init__"></a>

#### \_\_init\_\_

```python
def __init__(bridge: 'WizardUiBridge', request: MatrixRequest) -> None
```

Build the cells of the default shape with their start answers.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix.run"></a>

#### run

```python
def run() -> list[list[Optional[AnswerCell]]]
```

Ask the cells and menus and return the answers of the matrix.

**Raises**:

- `WizardBack` - The user stepped back from the first cell.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge._fake"></a>

# wizard\_ui\_bridge.\_fake

Fake unsupported typed form fields as text fields.

A wizard may use the float, date, time, date-time or duration form
fields with a bridge that overrides ask_form() but was written before
those field types existed. Such a bridge reports through
supports_form_field() that it cannot show them. This module lets the
wizard still use one form: each unsupported field is shown as a text
field, a wrapping validator parses the text and guides the user to a
convertible value, and the text answers are converted back to the
requested typed answers.

The whole form is shown by the bridge's own ask_form(), so the user still
sees and edits every field together. A bridge may let a form through
while its validator objects, so when an enabled faked field comes back
with text that cannot be converted, the form is asked again, every field
starting with the answer just given and the parse error as the reason.
The parsing, formatting and range messages are shared with the console
and Textual forms through the wizard_ui_bridge._parse module, so the
faked fields accept exactly the same text.

The bridge's ask_form() gets the validator as live_validator, or, with a
DeprecationWarning, as partial_validator when it was written before
live_validator existed.

<a id="wizard_ui_bridge._fake.LiveKwargs"></a>

## LiveKwargs Objects

```python
class LiveKwargs(TypedDict)
```

The keyword arguments that carry a validator to ask_form().

<a id="wizard_ui_bridge._fake.ask_form_faking"></a>

#### ask\_form\_faking

```python
def ask_form_faking(
        bridge: _FakeableBridge, long_question: str, ask_fields: AskFields, *,
        re_ask_reason: Optional[str],
        live_validator: Optional[LiveFormValidator]) -> AnswerFields
```

Show a form, faking the fields the bridge cannot show as text.

Raises RuntimeError when a field is unsupported and cannot be faked.

<a id="wizard_ui_bridge._fake.live_kwargs"></a>

#### live\_kwargs

```python
def live_kwargs(method: Callable[..., object],
                validator: Optional[LiveFormValidator]) -> LiveKwargs
```

Return validator as keyword arguments for a bridge's ask_form().

A method that takes neither live_validator nor **kwargs gets the
validator as partial_validator, which it calls with a row index and
never None, and a DeprecationWarning names the method.

<a id="wizard_ui_bridge._table_matrix"></a>

# wizard\_ui\_bridge.\_table\_matrix

Ask a table question as a matrix form.

The base WizardUiBridge.ask_table() describes the table as a matrix form
with TableMatrix, asks it with ask_matrix_form() and turns the answers
back into table cells. Row 0 of the matrix is a header of bold labels,
and each table row is the matrix row below it, so table row r is matrix
row r + 1. A read-only cell of a starting row is a label, and an editable
cell is a text cell, or a choice cell when it has choices. The last row
of the cell specification is bridge_helpers.new_row_template() with every
column editable, and the matrix repeats it for each row the user appends
below the starting rows. A matrix builds each row from its place in the
specification, so a starting row that is deleted and appended again is
that starting row again, with its labels and start values.

A TableCell separates the value an input starts with from what an empty
cell means, and so does an Ask*Cell: the value of an editable TableCell
is the start_value of its matrix cell, and its nullable is kept. The
matrix cell has no default, so an emptied cell means what an empty
TableCell means.

The partial check of a table is asked about one cell at a time, so the
partial validator of the matrix remembers each cell the user has changed
and checks the changed cell first, then the other changed cells in row
order. The first rejection is the result, its message prefixed with the
cell name when it is about another cell than the changed one. A bridge
that blocks submitting an invalid matrix thus blocks while any changed
cell is rejected, while a cell the user has not touched, such as an
empty cell of a new row, does not complain before the user reaches it.

<a id="wizard_ui_bridge._table_matrix.TableMatrix"></a>

## TableMatrix Objects

```python
class TableMatrix()
```

A table question described as the cells of a matrix form.

<a id="wizard_ui_bridge._table_matrix.TableMatrix.__init__"></a>

#### \_\_init\_\_

```python
def __init__(columns: Sequence[TableColumn],
             cells: Sequence[Sequence[TableCell]],
             partial_check: Optional[PartialCheck],
             help_text: Optional[str]) -> None
```

Build the matrix cells of the header, starting and new rows.

Each input cell gets help_text as its help text.

**Raises**:

- `ValueError` - A row of cells does not hold one cell per column.

<a id="wizard_ui_bridge._table_matrix.TableMatrix.request"></a>

#### request

```python
def request(question: str, min_rows: Optional[int],
            max_rows: Optional[int]) -> MatrixRequest
```

Return the matrix request of the table.

**Raises**:

- `ValueError` - A variable number of rows, with both min_rows and
  max_rows given, does not satisfy 0 <= min_rows <=
  number of starting rows <= max_rows.

<a id="wizard_ui_bridge._table_matrix.TableMatrix.values"></a>

#### values

```python
def values(answers: AnswerCells) -> list[list[Optional[str]]]
```

Return the table of cell values that matrix answers give.

<a id="wizard_ui_bridge._table_matrix.TableMatrix.cell_name"></a>

#### cell\_name

```python
def cell_name(_answers: AnswerCells, position: CellPosition) -> str
```

Return the name of a cell, such as 'city / Rename to'.

The texts of the read-only cells of the row, or 'Row 2' when it
has none, are followed by the header of the column.

<a id="wizard_ui_bridge._textual_widgets"></a>

# wizard\_ui\_bridge.\_textual\_widgets

Header, id, message and calendar helpers for the Textual screens.

The Textual screens show a header of messages above each question, and
they map widget ids back to form field indexes and matrix cell positions.
These pure helpers are kept apart from the screen classes so the main
bridge module stays small; they hold no screen state. The input of a
field or cell is built by wizard_ui_bridge._textual_cell.

A form screen shows every field at once but reports validation in one
shared status line, so the message helper here names the field a message
complains about; without that name the user cannot tell which of the
fields on the screen to correct. A matrix screen names a cell with
wizard_ui_bridge.matrix_helpers.message_name() instead.

<a id="wizard_ui_bridge._textual_widgets.plain_tooltip"></a>

#### plain\_tooltip

```python
def plain_tooltip(text: Optional[str]) -> Optional[Text]
```

Return a help text as a tooltip shown as it is, not as markup.

<a id="wizard_ui_bridge.bridge_helpers"></a>

# wizard\_ui\_bridge.bridge\_helpers

Helpers for implementing a WizardUiBridge.

The names without a leading underscore are the public helpers a bridge
implementation can use to interpret raw user answers the same way the
bundled bridges do, and the messages those bridges show when an answer
is not accepted.

The helpers that read a raw answer take an optional start_value for a
question that starts with a value. An empty answer then keeps the start
value, and the erase token ':e' (ERASE_TOKEN) becomes the empty answer
without a start value: the default, None when nullable, an empty string
for text, and nothing selected for a multi-choice. That is what a GUI
gives when the user empties a pre-filled input. A GUI bridge reading an
input widget passes no start_value, since an empty widget is empty.

<a id="wizard_ui_bridge.bridge_helpers.ERASE_TOKEN"></a>

#### ERASE\_TOKEN

empties a cell, or a console answer with a start value

<a id="wizard_ui_bridge.bridge_helpers.NO_CHOICE"></a>

#### NO\_CHOICE

the entry that selects no choice when nullable

<a id="wizard_ui_bridge.bridge_helpers.check_text_args"></a>

#### check\_text\_args

```python
def check_text_args(default: Optional[str],
                    sensitive: bool,
                    nullable: bool = False,
                    start_value: Optional[str] = None) -> None
```

Raise ValueError when text-question arguments are inconsistent.

A default is allowed neither for sensitive input nor together with
nullable, see arg_types.check_nullable. A start_value is not allowed
for sensitive input.

<a id="wizard_ui_bridge.bridge_helpers.question_with_default"></a>

#### question\_with\_default

```python
def question_with_default(question: str, default: Optional[str]) -> str
```

Return question with a bracketed default when one is given.

<a id="wizard_ui_bridge.bridge_helpers.text_answer"></a>

#### text\_answer

```python
def text_answer(text: str,
                nullable: bool,
                default: Optional[str],
                start_value: Optional[str] = None) -> Optional[str]
```

Return the public text answer for raw text from a bridge.

With a start value an empty text keeps it, and the erase token is an
empty text, see the module docstring.

<a id="wizard_ui_bridge.bridge_helpers.path_answer"></a>

#### path\_answer

```python
def path_answer(
        text: Optional[str],
        options: PathAskOptions) -> tuple[bool, Optional[Path], Optional[str]]
```

Return whether a path answer is final, its value, and retry reason.

Whitespace around the text is dropped, so text of only whitespace is
an empty answer, and a leading ~ stands for the home directory.

<a id="wizard_ui_bridge.bridge_helpers.ask_yes_no"></a>

#### ask\_yes\_no

```python
def ask_yes_no(reader: Callable[[Optional[str]], str | int],
               default: bool,
               re_ask_reason: Optional[str],
               start_value: Optional[bool] = None) -> bool
```

Re-ask through reader until a yes/no answer is understood.

With a start value an empty answer keeps it, and the erase token
gives the default.

<a id="wizard_ui_bridge.bridge_helpers.check_table_rows"></a>

#### check\_table\_rows

```python
def check_table_rows(columns: Sequence[TableColumn],
                     cells: Sequence[Sequence[TableCell]]) -> None
```

Raise ValueError unless each row of cells has a cell per column.

<a id="wizard_ui_bridge.bridge_helpers.check_row_bounds"></a>

#### check\_row\_bounds

```python
def check_row_bounds(rows: int, min_rows: Optional[int],
                     max_rows: Optional[int]) -> None
```

Raise ValueError when a variable-row table's bounds are unusable.

The rows are variable when both min_rows and max_rows are given, and
then 0 <= min_rows <= rows <= max_rows must hold, rows being the
number of starting rows.

<a id="wizard_ui_bridge.bridge_helpers.run_table"></a>

#### run\_table

```python
def run_table(ask: AskReader,
              show: Callable[[str], None],
              columns: Sequence[TableColumn],
              cells: list[list[TableCell]],
              question: str,
              re_ask_reason: Optional[str],
              partial_check: Optional[PartialCheck],
              help_text: Optional[str] = None) -> list[list[Optional[str]]]
```

Show one table question and fill its editable cells via ask.

The read-only cells stay fixed and only the editable cells are asked,
one at a time, through the ask reader, which gets help_text to show
when the user asks for help. This is the shared core of a fixed-row
table in any bridge that asks one question at a time.

<a id="wizard_ui_bridge.bridge_helpers.fill_cell"></a>

#### fill\_cell

```python
def fill_cell(ask: AskReader,
              columns: Sequence[TableColumn],
              row: list[TableCell],
              col: int,
              current: Optional[str],
              check: Callable[[Optional[str]], Optional[str]],
              help_text: Optional[str] = None) -> Optional[str]
```

Ask one editable cell until its value is accepted.

**Arguments**:

- `ask` - The ask reader used to read the cell value.
- `columns` - The table columns, used to build the prompt.
- `row` - The cells of the row being filled.
- `col` - The index of the cell being filled.
- `current` - The cell's current value, kept when the user presses
  enter and shown in the prompt.
- `check` - Records a candidate in the table and returns an error
  message, or None when the candidate is accepted.
- `help_text` - The help text the ask reader shows when the user asks
  for help, or None when there is no help.
  

**Returns**:

  The accepted cell value, or None for an empty nullable cell.

**Raises**:

- `WizardBack` - The user asked to return to the previous cell.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge.bridge_helpers.cell_checker"></a>

#### cell\_checker

```python
def cell_checker(
    table: list[list[Optional[str]]], position: tuple[int, int],
    partial_check: Optional[PartialCheck]
) -> Callable[[Optional[str]], Optional[str]]
```

Return a per-cell check that records a candidate and validates it.

<a id="wizard_ui_bridge.bridge_helpers.int_text"></a>

#### int\_text

```python
def int_text(text: str) -> Optional[int]
```

Return an integer from text, or None when text is not an integer.

<a id="wizard_ui_bridge.bridge_helpers.out_of_range"></a>

#### out\_of\_range

```python
def out_of_range(value: int, min_value: Optional[int],
                 max_value: Optional[int]) -> bool
```

Return whether value lies outside the inclusive bounds.

<a id="wizard_ui_bridge.bridge_helpers.range_error"></a>

#### range\_error

```python
def range_error(min_value: Optional[int], max_value: Optional[int]) -> str
```

Return the message shown when an integer is out of range.

<a id="wizard_ui_bridge.bridge_helpers.ask_one"></a>

#### ask\_one

```python
def ask_one(reader: Callable[[Optional[str]], str | int],
            choices: Sequence[str],
            default: Optional[str],
            re_ask_reason: Optional[str],
            *,
            nullable: bool = False,
            start_value: Optional[str] = None) -> Optional[str]
```

Re-ask through reader until one valid choice is selected.

When nullable an empty answer selects no choice, which is reported
as None. Otherwise an empty answer selects default, or is re-asked
when default is None. With a start value an empty answer keeps it,
and the erase token is an empty answer.

**Raises**:

- `ValueError` - default or start_value is not one of choices, or
  default is combined with nullable.

<a id="wizard_ui_bridge.bridge_helpers.offered_choices"></a>

#### offered\_choices

```python
def offered_choices(choices: Sequence[str],
                    nullable: bool) -> list[tuple[str, Optional[str]]]
```

Return the (label, answer) entries a single-choice list offers.

The entries are in display order. A nullable choice is led by the
entry (NO_CHOICE, None) that selects no choice, so a list control
offers it like any other entry and maps a picked row to its answer
by position, even if one of choices is itself named NO_CHOICE.

<a id="wizard_ui_bridge.bridge_helpers.ask_many"></a>

#### ask\_many

```python
def ask_many(reader: Callable[[Optional[str]], str | int],
             choices: Sequence[str],
             default: Optional[Sequence[str]],
             min_select: int,
             max_select: Optional[int],
             re_ask_reason: Optional[str],
             one_based: bool,
             start_value: Optional[Sequence[str]] = None) -> list[str]
```

Re-ask through reader until a valid set of choices is selected.

An empty answer selects default, or nothing when default is None.
With a start value an empty answer keeps it instead, and the erase
token selects nothing.

**Raises**:

- `ValueError` - The arguments break a rule of check_multi_args().

<a id="wizard_ui_bridge.bridge_helpers.match_token"></a>

#### match\_token

```python
def match_token(token: str, choices: Sequence[str],
                one_based: bool) -> Optional[str]
```

Map one menu index or name to a choice, or None when no match.

A token naming a choice exactly is that choice, also when it looks
like an index, such as a choice named '3'.

<a id="wizard_ui_bridge.bridge_helpers.multi_count_error"></a>

#### multi\_count\_error

```python
def multi_count_error(min_select: int, max_select: Optional[int]) -> str
```

Return the message shown when the selected count is not allowed.

<a id="wizard_ui_bridge.bridge_helpers.multi_count_message"></a>

#### multi\_count\_message

```python
def multi_count_message(count: int, min_select: int,
                        max_select: Optional[int]) -> Optional[str]
```

Return why count is not an allowed selection size, or None.

Every bridge accepts the same selection counts and explains a
rejected count with the same message, so each of them asks here
instead of repeating the bounds check and the wording.

<a id="wizard_ui_bridge.bridge_helpers.new_row_template"></a>

#### new\_row\_template

```python
def new_row_template(columns: Sequence[TableColumn],
                     cells: Sequence[Sequence[TableCell]]) -> list[TableCell]
```

Return the cell descriptors used for rows added to a table.

For each column, the new cell keeps the value, choices and nullable
flag shared by every template cell in that column. Where they differ
it falls back to no choices, not nullable and an empty value. The
empty value is an empty string for free text, but None, an empty
cell, when the column keeps its choices, as an empty string is not
one of them. A shared value is valid for shared choices, since every
template cell has been checked to hold one of its own choices.

<a id="wizard_ui_bridge.textual_bridge"></a>

# wizard\_ui\_bridge.textual\_bridge

Textual full-screen user interface bridge for the wizard.

This module provides the concrete Textual bridge used when the wizard
talks to a user through a real terminal. Each ask method runs a short
lived Textual application for one question and returns its result, which
keeps the one-question-at-a-time contract of WizardUiBridge while giving
the user a full-screen interface with selectable lists, check boxes,
whole forms and matrix forms. A table question is asked by the inherited
WizardUiBridge.ask_table() through ask_matrix_form().

Navigation keys exit a screen with no value and record which
WizardNavigation request to raise, so the bridge re-raises it after the
screen closes. Messages passed to show() and diagnostics written to
error_file() are buffered and rendered in the header of the next
screen, so nothing is written straight to the terminal where it would
corrupt the Textual display.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual"></a>

## WizardUiBridgeTextual Objects

```python
class WizardUiBridgeTextual(WizardUiBridge)
```

Bridge between the wizard and a Textual terminal interface.

Each ask method runs a short-lived Textual application for one
question and returns its result. Validation diagnostics written to
error_file() and messages passed to show() are buffered and rendered
in the header of the next question's screen, so nothing reaches the
terminal directly where it would corrupt the Textual display.

This bridge draws on the controlling terminal itself, so it takes no
streams. Use make_text_ui_bridge() to obtain this bridge when a
terminal is available and a console bridge otherwise.

The ask methods accept help_text but ignore it; ask_form() and
ask_matrix_form() show the help text of each field or cell as a
tooltip instead, and so does the inherited ask_table(), which asks
a table as a matrix form.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.__init__"></a>

#### \_\_init\_\_

```python
def __init__() -> None
```

Start with an empty diagnostics buffer and message list.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_text"></a>

#### ask\_text

```python
def ask_text(question: str,
             re_ask_reason: Optional[str] = None,
             nullable: bool = False,
             *,
             default: Optional[str] = None,
             sensitive: bool = False,
             start_value: Optional[str] = None,
             help_text: Optional[str] = None) -> Optional[str]
```

Ask for free text; see WizardUiBridge.ask_text.

The input starts with the start value, else the default.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_path"></a>

#### ask\_path

```python
def ask_path(question: str,
             re_ask_reason: Optional[str] = None,
             *,
             options: Optional[PathAskOptions] = None,
             help_text: Optional[str] = None) -> Optional[Path]
```

Ask for a path with a directory tree and editable path input.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_yes_no"></a>

#### ask\_yes\_no

```python
def ask_yes_no(question: str,
               default: bool,
               re_ask_reason: Optional[str] = None,
               *,
               start_value: Optional[bool] = None,
               help_text: Optional[str] = None) -> bool
```

Ask a yes/no question; see WizardUiBridge.ask_yes_no.

The start value, else the default, is highlighted.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_choice"></a>

#### ask\_choice

```python
def ask_choice(question: str,
               *,
               choices: Sequence[str],
               default: Optional[str] = None,
               re_ask_reason: Optional[str] = None,
               nullable: bool = False,
               start_value: Optional[str] = None,
               help_text: Optional[str] = None) -> Optional[str]
```

Ask the user to pick one choice; see ask_choice.

A nullable choice is offered with a leading '(none)' option that
selects no choice. The start value is highlighted, else '(none)'
when nullable, else the default.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_multi"></a>

#### ask\_multi

```python
def ask_multi(question: str,
              *,
              choices: Sequence[str],
              default: Optional[Sequence[str]] = None,
              min_select: int = 0,
              max_select: Optional[int] = None,
              re_ask_reason: Optional[str] = None,
              start_value: Optional[Sequence[str]] = None,
              help_text: Optional[str] = None) -> list[str]
```

Ask the user to pick several choices; see ask_multi.

The start value, else the default, is preselected.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_form"></a>

#### ask\_form

```python
def ask_form(
        long_question: str,
        ask_fields: AskFields,
        *,
        re_ask_reason: Optional[str] = None,
        partial_validator: Optional[PartialFormValidator] = None,
        live_validator: Optional[LiveFormValidator] = None) -> AnswerFields
```

Ask the user to fill a whole form on one screen; see ask_form.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_matrix_form"></a>

#### ask\_matrix\_form

```python
def ask_matrix_form(request: MatrixRequest,
                    *,
                    re_ask_reason: Optional[str] = None) -> AnswerCells
```

Ask the user to fill a whole matrix on one screen; see base.

The matrix is shown as a grid of labels and inputs, with buttons
to resize it when its bounds allow, see _MatrixApp.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.supports_form_field"></a>

#### supports\_form\_field

```python
def supports_form_field(field: AskField) -> bool
```

Show every form field type; see WizardUiBridge.

The Textual form has a widget for each field type, including a
text input for float, time and duration fields and a text input
with a calendar Pick button for date and date-time fields. A
nullable choice field has a drop-down that can be left blank.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.error_file"></a>

#### error\_file

```python
def error_file() -> StringIO
```

Return the in-memory stream shown on the next screen.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.show"></a>

#### show

```python
def show(message: str) -> None
```

Buffer a message for the next question's screen.

A message shown when no further question follows is not
displayed, because only a Textual screen renders it.

<a id="wizard_ui_bridge._textual_cell"></a>

# wizard\_ui\_bridge.\_textual\_cell

The input of one form field or matrix cell in the Textual bridge.

A form row and a matrix cell show the same kinds of input: a text input
for text, integers and the typed values, a path input with a Browse
button, a check box, a drop-down, a check-box list, and a date or
date-time input with a calendar Pick button. :func:`build_input` builds
the :class:`CellInput` for one Ask*Cell (every Ask*Field is one too),
which reads the current answer value, reports the input's own validation
error, writes a prefill into the input, enables or disables it, and opens
the directory picker or the calendar of a path or date input.

The input gets the id '{prefix}_{key}', such as 'field_3' in a form or
'cell_1_2' in a matrix, and its Browse or Pick button the id
'browse_{key}' or 'pick_{key}' and the class 'browse' or 'pick', so a
screen maps the id of an event's widget back to its field or cell.

The width hint of a cell sizes the text part of its input. Without one,
a compact input, as in a matrix, gets the width of
wizard_ui_bridge.matrix_helpers.compact_width(), and a compact path or
date input gets a narrow '…' button instead of Browse or Pick.

Textual posts a Changed event when an Input or a Select holding a value
is mounted, which reaches the screen after its on_mount, so such an
event is not a change by the user. :meth:`CellInput.settle` records the
answer and error of a mounted input, and :meth:`CellInput.take_change`
tells whether an event really changed them.

<a id="wizard_ui_bridge._textual_cell.CellInput"></a>

## CellInput Objects

```python
class CellInput()
```

The built input of one field or cell, and how to use it.

main is the input the user types in or selects from, which carries
the id of the field or cell, and button the Browse or Pick button of
a path or date input. widget is the widget to mount: main, or a row
of main and its button.

<a id="wizard_ui_bridge._textual_cell.CellInput.__init__"></a>

#### \_\_init\_\_

```python
def __init__(cell: AskCell,
             main: Widget,
             button: Optional[Button] = None) -> None
```

Store the cell and its widgets, with no answer seen yet.

<a id="wizard_ui_bridge._textual_cell.CellInput.value"></a>

#### value

```python
def value() -> Optional[PrefillValueType]
```

Return the current answer value read from the input.

An empty input gives the default, None when nullable, or an empty
string for text. An input that fails its own check, such as text
that is not a valid answer or too few chosen items, reads as not
answered (see form_helpers.unanswered_value()), and error() tells
why.

<a id="wizard_ui_bridge._textual_cell.CellInput.answer"></a>

#### answer

```python
def answer() -> AnswerCell
```

Return the current answer of the field or cell.

<a id="wizard_ui_bridge._textual_cell.CellInput.error"></a>

#### error

```python
def error() -> Optional[str]
```

Return the input's own validation error, or None when valid.

<a id="wizard_ui_bridge._textual_cell.CellInput.settle"></a>

#### settle

```python
def settle() -> None
```

Record what the input holds as seen, once mounted.

<a id="wizard_ui_bridge._textual_cell.CellInput.take_change"></a>

#### take\_change

```python
def take_change() -> bool
```

Return whether what the input holds changed since last seen.

What it holds now is recorded as seen, so an event that only
repeats it, such as the one Textual posts when the input is
mounted, is not taken as a change. The content is compared, not
the answer, since different text can give the same answer and
error, such as an empty and an unreadable integer.

<a id="wizard_ui_bridge._textual_cell.CellInput.write"></a>

#### write

```python
def write(value: PrefillValueType) -> None
```

Write a prefill value into the input, even when it is disabled.

The value has been checked against the cell type, see
wizard_ui_bridge.form_helpers.prefill_value(). Setting the widget
value raises the framework's change event, so the screen updates
as if the user had typed it; an equal value raises none.

<a id="wizard_ui_bridge._textual_cell.CellInput.set_enabled"></a>

#### set\_enabled

```python
def set_enabled(enabled: bool) -> None
```

Enable or disable the input and any button beside it.

<a id="wizard_ui_bridge._textual_cell.CellInput.wants_calendar"></a>

#### wants\_calendar

```python
def wants_calendar() -> bool
```

Return whether a date input holds the calendar pick token.

Typing the '?' token into a date or date-time input is an
alternative to pressing the Pick button. The token is left in the
input until the calendar closes, when it is replaced by the
picked date or cleared on cancel.

<a id="wizard_ui_bridge._textual_cell.CellInput.open_dialog"></a>

#### open\_dialog

```python
def open_dialog() -> None
```

Open the directory picker or the calendar of the input.

The picker is seeded with the path typed so far and the calendar
with the date typed so far.

<a id="wizard_ui_bridge._textual_cell.build_input"></a>

#### build\_input

```python
def build_input(cell: AskCell,
                prefix: str,
                key: str,
                compact: bool = False) -> CellInput
```

Build the input of an input cell or field, see the module docstring.

A label cell has no input and must not be passed. The help text of
the cell is the tooltip of the input.

