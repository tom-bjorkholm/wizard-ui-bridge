# Table of Contents

* [wizard\_ui\_bridge](#wizard_ui_bridge)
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
    * [given\_values](#wizard_ui_bridge.matrix_cell_defs.AskRangeCell.given_values)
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
* [wizard\_ui\_bridge.duration\_style](#wizard_ui_bridge.duration_style)
  * [DurationFormat](#wizard_ui_bridge.duration_style.DurationFormat)
  * [DurationStyle](#wizard_ui_bridge.duration_style.DurationStyle)
  * [duration\_hint](#wizard_ui_bridge.duration_style.duration_hint)
  * [parse\_duration](#wizard_ui_bridge.duration_style.parse_duration)
  * [format\_duration](#wizard_ui_bridge.duration_style.format_duration)
  * [rewrite\_duration](#wizard_ui_bridge.duration_style.rewrite_duration)
* [wizard\_ui\_bridge.factory](#wizard_ui_bridge.factory)
  * [textual\_installed](#wizard_ui_bridge.factory.textual_installed)
  * [load\_textual\_bridge](#wizard_ui_bridge.factory.load_textual_bridge)
  * [UiBridgeType](#wizard_ui_bridge.factory.UiBridgeType)
  * [make\_text\_ui\_bridge](#wizard_ui_bridge.factory.make_text_ui_bridge)
* [wizard\_ui\_bridge.calendar\_helpers](#wizard_ui_bridge.calendar_helpers)
  * [WEEKDAYS](#wizard_ui_bridge.calendar_helpers.WEEKDAYS)
  * [NAV\_ACTIONS](#wizard_ui_bridge.calendar_helpers.NAV_ACTIONS)
  * [month\_weeks](#wizard_ui_bridge.calendar_helpers.month_weeks)
  * [shift\_month](#wizard_ui_bridge.calendar_helpers.shift_month)
  * [day\_out\_of\_range](#wizard_ui_bridge.calendar_helpers.day_out_of_range)
  * [date\_of](#wizard_ui_bridge.calendar_helpers.date_of)
  * [calendar\_seed](#wizard_ui_bridge.calendar_helpers.calendar_seed)
  * [combined\_text](#wizard_ui_bridge.calendar_helpers.combined_text)
* [wizard\_ui\_bridge.parse](#wizard_ui_bridge.parse)
  * [TYPED\_CELLS](#wizard_ui_bridge.parse.TYPED_CELLS)
  * [parse\_float](#wizard_ui_bridge.parse.parse_float)
  * [parse\_date](#wizard_ui_bridge.parse.parse_date)
  * [parse\_time](#wizard_ui_bridge.parse.parse_time)
  * [parse\_datetime](#wizard_ui_bridge.parse.parse_datetime)
  * [is\_typed](#wizard_ui_bridge.parse.is_typed)
  * [field\_hint](#wizard_ui_bridge.parse.field_hint)
  * [format\_value](#wizard_ui_bridge.parse.format_value)
  * [format\_optional](#wizard_ui_bridge.parse.format_optional)
  * [default\_text](#wizard_ui_bridge.parse.default_text)
  * [ordered\_range\_error](#wizard_ui_bridge.parse.ordered_range_error)
  * [resolve\_typed](#wizard_ui_bridge.parse.resolve_typed)
  * [typed\_value](#wizard_ui_bridge.parse.typed_value)
  * [typed\_error](#wizard_ui_bridge.parse.typed_error)
  * [tidy\_text](#wizard_ui_bridge.parse.tidy_text)
  * [int\_answer](#wizard_ui_bridge.parse.int_answer)
  * [int\_value](#wizard_ui_bridge.parse.int_value)
  * [int\_error](#wizard_ui_bridge.parse.int_error)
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

<a id="wizard_ui_bridge"></a>

# wizard\_ui\_bridge

Public API for the wizard user interface bridge.

A wizard asks a user a series of questions. WizardUiBridge is the
user-interface-independent way to ask them, so that one wizard can run
on a plain console, on a full-screen Textual user interface, or on any
other bridge an application implements.

The Textual bridge needs the optional textual package, installed with
the extra `wizard-ui-bridge[textual]`. Textual is imported only when
the Textual bridge is actually used, so importing this package, or
asking for WizardUiBridgeConsole, never imports Textual. Asking for
WizardUiBridgeTextual without textual installed raises ImportError
naming the extra to install.

Helpers for implementing a bridge of your own are in the modules
wizard_ui_bridge.bridge_helpers, wizard_ui_bridge.form_helpers and
wizard_ui_bridge.matrix_helpers. How a duration is written, read back
and shown is in the module wizard_ui_bridge.duration_style.

The modules wizard_ui_bridge.parse and wizard_ui_bridge.calendar_helpers
hold the text parsing and calendar logic shared by the bridges living in
the same repository as this package. They come with no backward
compatibility guarantees: their API can change in breaking ways without
notice.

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
  A disabled row is still submitted with its latest
  value, or with None (even when not nullable) or an
  earlier value when its input holds no valid value.
  That value is kept only to start the row with when
  the user returns to it; an application must not use
  it as a result of the wizard.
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
  among the field's choices, a negative duration, and
  any prefill of a sensitive field, are ignored.
  prefill_values is a live-editing convenience only
  and is ignored when the form is submitted, so an
  application must still apply the same default on
  submit.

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
TypeError; a choice value not among the cell's choices, a negative
duration and any prefill of a sensitive cell are dropped.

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

<a id="wizard_ui_bridge.matrix_cell_defs.AskRangeCell.given_values"></a>

#### given\_values

```python
def given_values() -> list[_OrderedT]
```

Return the start, default and bounds, in that order, if given.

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

**Attributes**:

- `duration_style` - Which ways of writing the duration are accepted,
  which way values are shown in, and which ways are
  rewritten into it when the user leaves the cell,
  see wizard_ui_bridge.duration_style. The default
  style accepts every way and shows days.
  Keyword-only; any other type raises TypeError.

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
  empty, or when the choice is disabled by a validator because
  it is irrelevant given the current state of the form.
  Otherwise None only tells a validator that a choice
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

An unordered collection, such as a set, has no order to show the
choices in and no index to answer with, so it is no sequence here.

**Raises**:

- `TypeError` - choices is a str, no sequence, or holds a non-string.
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

- `TypeError` - choices is no sequence of strings, see
  check_choices().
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

- `TypeError` - choices is no sequence of strings, see
  check_choices().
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

- `TypeError` - choices is no sequence of strings, see
  check_choices().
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
  to do so. A disabled cell is still submitted with its
  latest value, or with None (even when not nullable)
  or an earlier value when its input holds no valid
  value. That value is kept only to start the cell with
  when the user returns to it; an application must not
  use it as a result of the wizard.
- `prefill_values` - Values the validator asks the bridge to place into
  other cells' inputs, as a tuple of
  (cell_position, value) pairs. Each value must match
  the answer type of the cell in that position. A bridge
  applies each request when the matrix is first shown
  and during live editing as if the user had typed
  the value; setting a value equal to the one already
  there is a no-op, so a validator that emits a stable
  value does not loop. The validator owns idempotency:
  it should emit a prefill only when it means to fill
  or overwrite the target. A prefill aimed at the cell
  that just changed is ignored, so writing back never
  fights the user's current edit; when the matrix is
  first shown no cell has changed, so none is ignored.
  A prefill aimed at a disabled cell is still applied,
  so the value shows in the greyed cell and takes effect
  if the cell is later enabled. A cell position outside
  the matrix, a label cell, or a value whose type does
  not match the cell, raises an exception, since all
  are validator bugs. A choice or multi-choice value not
  among the cell's choices, a negative duration, and
  any prefill of a sensitive cell, are ignored.
  prefill_values is a live-editing convenience only
  and is ignored when the form is submitted, so an
  application must still apply the same default on
  submit.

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
submitted form, unless the field is disabled, see disable_row_idxs of
PartFormValidationResult.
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
a negative duration, which no text can show, and a multi-choice value
with no valid member, are dropped instead, so a portable validator
stays safe. A multi-choice value keeps only its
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
label cell must not be passed. An integer too large for a float
field is such an ignored prefill.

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
DeprecationWarning; the user then cannot empty the answer. Likewise
it asks a nullable choice cell of a matrix form or table through an
ask_choice() that lacks nullable as a choice that is not nullable.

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
- `max_rows` - Maximum number of rows the user may grow the table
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
message when the form is not valid, and skips asking the fields
listed in disable_row_idxs, which keep their current answer: the
latest answer or prefill, else their start value, default or
not-yet-answered value. Each prefill is applied to the answers at
once, as if the user had typed it, also to a disabled field, and
is the start value of its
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
returns True only for the field types the oldest form bridges support,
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
with a supported field that asks the question and inserts a live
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
for the whole matrix, without showing its message, then after each
cell is answered and after each change of shape. Its message is
shown when the matrix is not valid, its disabled cells are skipped
and keep their answers, and each prefill is applied to the answers
at once, as if the user had typed it, also to a disabled cell, and
is the start value of its cell when that cell is asked. A cell
asked again after WizardBack starts with the answer the user gave
it. The message is advisory only: the matrix is returned even when
it is not valid, so the wizard must check the answers.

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

<a id="wizard_ui_bridge.duration_style"></a>

# wizard\_ui\_bridge.duration\_style

How a duration is written as text, read back and shown.

One length of time can be written in several ways, and which ways are
clear depends on what the duration means. Hours of work on a task read
well as ``24:00:00`` but mislead as ``1 d``, which suggests a working
day, while the time until a course ends reads well as ``1 w`` but
misleads as ``168:00:00``. A DurationStyle says which ways a duration
cell accepts, which way it shows values in, and which accepted ways are
rewritten into that shown way when the user leaves the cell.

A duration is written as a plain number of seconds, or as parts in
descending order: a number of weeks with ``w``, a number of days with
``d``, then an hour part that is either a number of hours with ``h`` or
a clock ``H:MM:SS``. The first part written, the leading part, names
the DurationFormat of the text, so ``0 d 5 h`` is written in days. Only
the leading part may exceed its normal range (fewer than 7 days, 24
hours, 60 minutes or 60 seconds), only the last part may have a decimal
fraction, and a clock always has all three numbers, since ``5`` in ``05:30``
could mean 5 hours or 5 minutes. Each number is digits, of any script,
with an optional decimal point followed by more digits; unlike a float
field it takes no sign, underscore, exponent or bare point, such as
``.5`` or ``5.``.

parse_duration() reads a text under a style, format_duration() writes a
value in the style's preferred way, duration_hint() describes the
accepted ways, and rewrite_duration() turns accepted text into the
preferred way when the style asks for it.

<a id="wizard_ui_bridge.duration_style.DurationFormat"></a>

## DurationFormat Objects

```python
class DurationFormat(Enum)
```

A way of writing a duration, named by its leading part.

SECONDS is a plain number of seconds, such as ``90`` or ``1.5``.
HOURS is a number of hours, such as ``5 h`` or ``5.5 h``.
CLOCK is hours, minutes and seconds, such as ``4999:15:16``; the
hours may exceed 23.
DAYS starts with a number of days, such as ``2 d``, ``3 d 5 h`` or
``4 d 05:00:00``.
WEEKS starts with a number of weeks, such as ``1 w``, ``1 w 2 d`` or
``1 w 2 d 05:00:00``.

<a id="wizard_ui_bridge.duration_style.DurationStyle"></a>

## DurationStyle Objects

```python
@dataclass(frozen=True)
class DurationStyle()
```

Which ways a duration cell accepts, shows and rewrites.

The default style accepts every format, shows values in days with
short forms, and rewrites nothing.

**Attributes**:

- `accepted` - The formats a user may write; text in another format is
  rejected, and the error suggests the preferred text. It
  must name at least one format.
- `preferred` - The format values are shown in: a start value, a
  default, a prefill and the bounds in a range error. It
  must be accepted. With WEEKS or DAYS preferred, a zero
  leading part is left out while the format that then
  leads is accepted: with HOURS accepted, 5 hours in DAYS
  is shown as ``5 h``, otherwise as ``0 d 5 h``. HOURS
  is preferred at a cost: a value that is no whole number
  of millionths of an hour, such as 20 minutes, is shown
  rounded, as ``0.333333 h``. That shown text then reads
  back as a slightly different value, so an untouched
  start value or default can come back changed, and
  even fall outside min_value or max_value.
- `rewritten` - The accepted formats that a graphical or textual bridge
  rewrites into the preferred format when the user leaves
  a cell holding a valid value. Naming the preferred
  format itself tidies its text, such as ``5:0:0`` into
  ``05:00:00``. A console has no such moment, so it never
  rewrites. Every rewritten format must be accepted.
- `short_forms` - When True, zero parts may be left out, as in ``2 d``
  or ``1 w 5 h``, and values are shown so. When False,
  a text in WEEKS or DAYS must write every part down to
  a full clock, as in ``1 w 0 d 05:00:00``.
- `normalized` - When True, the leading part may exceed its normal
  range only when no larger unit is accepted: with
  WEEKS and DAYS accepted, ``6 d`` is valid but ``8 d``
  must be written ``1 w 1 d``. The preferred format must
  then lead with the largest accepted unit.
  
  A container that is not a frozenset, or a member that is not a
  DurationFormat, raises TypeError; other broken rules raise ValueError.

<a id="wizard_ui_bridge.duration_style.duration_hint"></a>

#### duration\_hint

```python
def duration_hint(style: DurationStyle) -> str
```

Return a hint naming the ways a style accepts, largest first.

<a id="wizard_ui_bridge.duration_style.parse_duration"></a>

#### parse\_duration

```python
def parse_duration(text: str,
                   style: DurationStyle) -> tuple[timedelta, DurationFormat]
```

Return the duration a text gives under a style, and its format.

Surrounding whitespace is ignored, and so is the case of the unit
letters. Raises ValueError with a message for the user when the text
is no duration, too large for a timedelta, or breaks a rule of the
style; for a broken rule the message suggests the preferred text.

<a id="wizard_ui_bridge.duration_style.format_duration"></a>

#### format\_duration

```python
def format_duration(
        value: timedelta,
        style: DurationStyle,
        rounding: Literal['nearest', 'up', 'down'] = 'nearest') -> str
```

Return a duration written in a style's preferred way.

The text reads back under the style as the same value, except that
a preferred HOURS rounds to millionths of an hour: to the nearest by
default, or up or down, such as for a minimum or maximum the text
must not fall outside of. It never rounds past the largest timedelta,
so the text always reads back. Raises ValueError for a negative
duration, which no text gives.

<a id="wizard_ui_bridge.duration_style.rewrite_duration"></a>

#### rewrite\_duration

```python
def rewrite_duration(text: str, style: DurationStyle) -> str
```

Return text in the preferred way when a style rewrites its format.

Text that is no valid duration under the style, or whose format is
not rewritten, is returned unchanged.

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

<a id="wizard_ui_bridge.calendar_helpers"></a>

# wizard\_ui\_bridge.calendar\_helpers

Month calendar helpers shared by the bridges in this repository.

No backward compatibility guarantees: this module is intended primarily
for the bridges living in the same repository as wizard-ui-bridge, that
is the Textual bridge of this package and the Tk bridge of the
wizard-tk-bridge package. Its API can change in breaking ways in any
release, without notice and without deprecation. A package that imports
it should pin the exact version of wizard-ui-bridge.

A date field or cell, and the date part of a date-time field or cell,
can be picked from a month calendar. These helpers hold the calendar
logic that does not depend on the user interface toolkit: the weekday
headers and weeks of a month, stepping between months, which days lie
outside the bounds, the month the calendar opens on, and the input text
for a picked day. The text is read with wizard_ui_bridge.parse, so the
calendar agrees with the input on the accepted text.

<a id="wizard_ui_bridge.calendar_helpers.WEEKDAYS"></a>

#### WEEKDAYS

The weekday headers, from Monday, as month_weeks() lays out a week.

<a id="wizard_ui_bridge.calendar_helpers.NAV_ACTIONS"></a>

#### NAV\_ACTIONS

The navigation actions shift_month() takes, in the order shown.

<a id="wizard_ui_bridge.calendar_helpers.month_weeks"></a>

#### month\_weeks

```python
def month_weeks(year: int, month: int) -> list[list[int]]
```

Return the weeks of a month as day numbers, 0 for padding days.

<a id="wizard_ui_bridge.calendar_helpers.shift_month"></a>

#### shift\_month

```python
def shift_month(year: int, month: int, action: str) -> tuple[int, int]
```

Return the year and month reached by one navigation action.

The action is one of NAV_ACTIONS; any other action raises ValueError.
A step that would leave the supported date range stays on the month
shown, so the view never wraps around to the other end of a year.

<a id="wizard_ui_bridge.calendar_helpers.day_out_of_range"></a>

#### day\_out\_of\_range

```python
def day_out_of_range(day: date, minimum: Optional[date],
                     maximum: Optional[date]) -> bool
```

Return whether a day lies outside the inclusive date bounds.

<a id="wizard_ui_bridge.calendar_helpers.date_of"></a>

#### date\_of

```python
def date_of(value: Optional[object]) -> Optional[date]
```

Return the date part of a date or datetime, or None.

<a id="wizard_ui_bridge.calendar_helpers.calendar_seed"></a>

#### calendar\_seed

```python
def calendar_seed(field: AskCell,
                  text: str) -> tuple[date, Optional[date], Optional[date]]
```

Return the calendar seed date and its inclusive day bounds.

The field is a date or date-time field or cell, and text its input.
A date-time field's bounds are its date parts, so the calendar offers
the acceptable days and the input validates the exact date-time. The
seed is the typed date, else the default, else today moved within
the bounds, so an empty input opens on a month with days to pick.

<a id="wizard_ui_bridge.calendar_helpers.combined_text"></a>

#### combined\_text

```python
def combined_text(field: AskCell, picked: date, current: str) -> str
```

Return the input text for a picked date, keeping any typed time.

The field is a date or date-time field or cell, and current the text
of its input before the pick. A date-time keeps the time and time
zone typed in current; without a readable one it gets midnight in
the time zone of the field's own date-times, see _field_zone().

<a id="wizard_ui_bridge.parse"></a>

# wizard\_ui\_bridge.parse

Text parsing and formatting shared by the bridges in this repository.

No backward compatibility guarantees: this module is intended primarily
for the bridges living in the same repository as wizard-ui-bridge, that
is the console and Textual bridges of this package and the Tk bridge of
the wizard-tk-bridge package. Its API can change in breaking ways in any
release, without notice and without deprecation. A package that imports
it should pin the exact version of wizard-ui-bridge. A bridge of your
own should prefer the stable helpers of wizard_ui_bridge.bridge_helpers,
wizard_ui_bridge.form_helpers, wizard_ui_bridge.matrix_helpers and
wizard_ui_bridge.duration_style.

The float, date, time, date-time and duration form fields and matrix
cells, the typed cells, all need to turn the text of a user into a typed
value and a typed value back into text. This module holds that shared
conversion, together with the human-readable hints and error messages,
and the same for the text of an integer cell, so every bridge agrees on
the accepted text. Every Ask*Field derives from its Ask*Cell, so each
function taking a cell takes a field too.

A duration is read and written as the DurationStyle of its field or
cell says, see wizard_ui_bridge.duration_style, so every function that
turns a typed value into text takes the field or cell too. Dates, times
and date-times use the ISO 8601 forms accepted by the standard library
fromisoformat() parsers.

The text helpers of wizard_ui_bridge.bridge_helpers and
wizard_ui_bridge.duration_style that the bridges use together with
these are re-exported here, so a bridge finds all its parsing in one
module.

<a id="wizard_ui_bridge.parse.TYPED_CELLS"></a>

#### TYPED\_CELLS

The typed cell classes, each the base of one typed form field class.

<a id="wizard_ui_bridge.parse.parse_float"></a>

#### parse\_float

```python
def parse_float(text: str) -> Optional[float]
```

Return a finite float from text, or None when not a number.

The text is read as Python's float() reads it: surrounding whitespace,
a sign, underscores between digits, the decimal digits of any script,
a decimal point with digits on one side only, such as '.5', and an
exponent are accepted. An infinity or NaN is not a number here.

<a id="wizard_ui_bridge.parse.parse_date"></a>

#### parse\_date

```python
def parse_date(text: str) -> Optional[date]
```

Return an ISO date from text, or None when not a valid date.

<a id="wizard_ui_bridge.parse.parse_time"></a>

#### parse\_time

```python
def parse_time(text: str) -> Optional[time]
```

Return an ISO time from text, or None when not a valid time.

A time of 24:00 is the same time of day as 00:00.

<a id="wizard_ui_bridge.parse.parse_datetime"></a>

#### parse\_datetime

```python
def parse_datetime(text: str) -> Optional[datetime]
```

Return an ISO date-time from text, or None when not valid.

A time of 24:00 is 00:00 of the next day.

<a id="wizard_ui_bridge.parse.is_typed"></a>

#### is\_typed

```python
def is_typed(field: AskCell) -> bool
```

Return whether field is one of the typed fields or cells.

<a id="wizard_ui_bridge.parse.field_hint"></a>

#### field\_hint

```python
def field_hint(field: AskCell) -> str
```

Return the accepted-format hint shown for a typed field or cell.

<a id="wizard_ui_bridge.parse.format_value"></a>

#### format\_value

```python
def format_value(
        field: AskCell,
        value: object,
        rounding: Literal['nearest', 'up', 'down'] = 'nearest') -> str
```

Return the text a typed value of a field or cell round-trips from.

A duration is written in the preferred way of the field's style,
rounded as format_duration() says. Any other value, also of a cell
that is not typed, is written with str().

<a id="wizard_ui_bridge.parse.format_optional"></a>

#### format\_optional

```python
def format_optional(field: AskCell,
                    value: Optional[_OrderedValue]) -> Optional[str]
```

Return value as the text a user types for it, or None for None.

<a id="wizard_ui_bridge.parse.default_text"></a>

#### default\_text

```python
def default_text(field: AskCell) -> str
```

Return the starting text of a typed field or cell.

That is its start value, else its default, formatted, else ''.

<a id="wizard_ui_bridge.parse.ordered_range_error"></a>

#### ordered\_range\_error

```python
def ordered_range_error(field: AskCell, minimum: Optional[object],
                        maximum: Optional[object]) -> str
```

Return the message shown when a typed value is out of range.

A bound is rounded inwards when it is shown rounded, see
format_duration(), so the bound as shown can be typed and accepted.

<a id="wizard_ui_bridge.parse.resolve_typed"></a>

#### resolve\_typed

```python
def resolve_typed(
        field: AskCell, text: Optional[str]
) -> tuple[Optional[PrefillValueType], Optional[str]]
```

Return the typed value for a typed field's or cell's text, and error.

A None text is an empty nullable answer, which is valid and has no
value. Otherwise the text is parsed and range-checked for the field's
type; the error is the reason to re-ask when the value is not usable.

<a id="wizard_ui_bridge.parse.typed_value"></a>

#### typed\_value

```python
def typed_value(field: AskCell, text: str) -> Optional[PrefillValueType]
```

Return the typed value of a typed field or cell for widget text.

An empty text yields the field default, matching how the console form
treats an empty answer; a text of only whitespace is empty too. Other
text is parsed; unparsable or out-of-range text yields None, and the
caller reports the error through typed_error().

<a id="wizard_ui_bridge.parse.typed_error"></a>

#### typed\_error

```python
def typed_error(field: AskCell, text: str) -> Optional[str]
```

Return the parse or range error of a typed field's or cell's text.

Empty text, or text of only whitespace, is accepted when the field is
nullable or has a default, and otherwise reports that a value is
required.

<a id="wizard_ui_bridge.parse.tidy_text"></a>

#### tidy\_text

```python
def tidy_text(field: AskCell, text: str) -> str
```

Return the text a field or cell shows once the user leaves it.

A duration holding a valid value in a format its style rewrites gets
the preferred text for the same value; any other text is kept.

<a id="wizard_ui_bridge.parse.int_answer"></a>

#### int\_answer

```python
def int_answer(
        text: str, nullable: bool, min_value: Optional[int],
        max_value: Optional[int],
        default: Optional[int]) -> tuple[bool, Optional[int], Optional[str]]
```

Return whether an integer answer is final, its value, and a reason.

An empty answer, or one of only whitespace, takes the default, is
None when nullable, or is re-asked otherwise. Any other answer must
parse as an integer that lies within the inclusive bounds. A final
answer has no reason; one to re-ask has no value.

<a id="wizard_ui_bridge.parse.int_value"></a>

#### int\_value

```python
def int_value(cell: AskIntCell, text: str) -> Optional[int]
```

Return the value of an integer field or cell for widget text.

It reads as typed_value() does: empty text, or text of only
whitespace, yields the default, and text that is no integer within
the bounds yields None, reported by int_error().

<a id="wizard_ui_bridge.parse.int_error"></a>

#### int\_error

```python
def int_error(cell: AskIntCell, text: str) -> Optional[str]
```

Return the error of an integer field's or cell's text, or None.

It checks as typed_error() does: empty text, or text of only
whitespace, is accepted when the cell is nullable or has a default.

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
an empty answer, and a leading ~ stands for the home directory. An
empty answer gives the default, checked and expanded as if the user
had typed it, so every bridge gives the same path for it.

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

The candidate is in the table while partial_check sees it; a rejected
candidate is taken out again, so the cell keeps its accepted value
also when the user steps back instead of answering again.

<a id="wizard_ui_bridge.bridge_helpers.int_text"></a>

#### int\_text

```python
def int_text(text: str) -> Optional[int]
```

Return an integer from text, or None when text is not an integer.

The text is read as Python's int() reads it: surrounding whitespace,
a sign, underscores between digits and the decimal digits of any
script are accepted, so ' +1_000 ' is 1000.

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

