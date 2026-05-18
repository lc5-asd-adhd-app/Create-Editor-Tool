# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Editor Tool for Hardcover** is an automation tool for preparing Japanese-language manuscripts for publication. It processes Word documents to organize them into a format suitable for submission to printing facilities. The tool handles formatting, terminology management, index creation, and other processes to minimize manual work.

## Key Characteristics

### Language and Content
- **Primary language**: Japanese
- **Mixed language support**: Includes specialized terminology, references, and citations in English, French, German, and other languages (minority)
- The tool must preserve and properly handle these multilingual elements

### Core Input/Output
- **Primary input**: Word documents (.docx)
- **Secondary input/output**: Excel spreadsheets (.xlsx) for terminology management, indexing, and related tasks
- **Output**: Word documents formatted according to publishing house specifications

### Primary Functionality
The tool provides features to organize and transform Word documents into the user's desired format, automating as much of the editing and preparation process as possible.

## Important Considerations

### Printing House Compliance
- Output documents must conform to printing house submission standards
- Formatting requirements should be clearly documented as they become known
- Test against actual printing house specifications during development

### Multilingual Text Processing
- Handle language-mixed text carefully, especially in indices and term lists
- Preserve language-specific formatting (e.g., spacing rules vary by language)
- Specialized terminology may have specific formatting requirements

### Document Processing
- Maintain document integrity through transformations
- Preserve document structure (chapters, sections, footnotes, etc.) appropriately
- Handle edge cases in Word document structure gracefully

## Development Setup

Commands and setup procedures will be added as the project structure is established.
