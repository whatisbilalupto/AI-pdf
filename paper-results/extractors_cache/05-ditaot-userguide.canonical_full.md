---
schema_version: "1.0.0"
doc_id: "ext-userguide-book"
title: "DITA Open Toolkit User Guide 4.4"
dita_ot_version: "4.4.2"
---
# DITA Open Toolkit User Guide 4.4
## DITA Open Toolkit 4.4
*DITA Open Toolkit, or DITA-OT for short, is a set of Java-based, open-source tools that provide processing for content authored in the Darwin Information Typing Architecture.*
> **[NOTE]** While the DITA standard is owned and developed by OASIS, the DITA Open Toolkit project is governed separately. DITA-OT is an independent, open-source implementation of the DITA standard.
### DITA-OT documentation
The DITA Open Toolkit documentation provides information about installing, running, configuring, and extending the toolkit.
- This first part includes Release Notes with information on the changes in the current release, and the Authoring formats and Output formats that are provided in the default installation of DITA-OT 4.4.
- Installing DITA Open Toolkit shows how to install the toolkit and run a build to verify the installation.
- Publishing DITA content explains the methods that can be used to publish DITA content to other formats, including the `dita` command, Ant, and the Java API, along with information on building output from a containerized environment such as Docker or GitHub Actions.
- Configuring DITA-OT explains how to adjust DITA Open Toolkit behavior via `dita` command arguments and options, parameter settings, and configuration properties.
- Extending DITA-OT with plug-ins explains how to install, remove, and discover plug-ins, and create custom plug-ins to change the default transformations or add new output formats.
- Error messages and troubleshooting contains information about resolving problems that you might encounter.
- Reference topics provide additional information about the DITA Open Toolkit Architecture, DITA specification support, and other DITA and DITA-OT resources.
### DITA Open Toolkit 4.4 Release Notes
*DITA Open Toolkit 4.4 provides a new JSON log option and support for additional features in the upcoming DITA 2.0 standard, including the keytext and linktitle elements, new class attributes for navtitle, and new chunking code.*
DITA-OT releases follow semantic versioning guidelines. Version numbers use the `major.minor.patch` syntax, where `major` versions may include incompatible API changes, `minor` versions add functionality in a backwards-compatible manner and `patch` versions are maintenance releases that include backwards-compatible bug fixes.
> **[TIP]** Download the `dita-ot-4.4.2.zip` package from the project website at dita-ot.org/download.
#### Requirements: Java 17
DITA-OT 4.4 is designed to run on Java version 17 or later and built and tested with the Open Java Development Kit (OpenJDK). Compatible Java distributions are available from multiple sources: You can download Oracle distributions from oracle.com/java under commercial license. Eclipse Temurin is the free OpenJDK distribution available from adoptium.net. Free OpenJDK distributions are also provided by Amazon Corretto, Azul Zulu, and Red Hat. Java versions are also available via package managers such as Chocolatey, Homebrew, or SDKMAN!
[NOTE] The Java virtual machine is generally backwards compatible, so class files built with earlier versions should still run correctly with Java 17 and DITA-OT 4.4. If your DITA-OT installation contains plug-ins with custom Java code, you may need to recompile these with Java 17 — but in most cases, this step should not be necessary.
#### DITA-OT 4.4.2 released November 14, 2026
DITA Open Toolkit 4.4.2 is a maintenance release that includes the following bug fixes.
- In earlier versions, specializations of the props attribute, such as deliveryTarget, were not cascaded within maps. When a topicgroup or other map element set a value for one of these attributes, the value was lost when the group was unwrapped during preprocessing, so DITAVAL `passthrough` actions did not produce the expected output for nested topic references. Specializations of props are now cascaded within maps as required by the DITA specification. Cascading from maps to topics is not yet covered by this change. #4563, #4640
- In DITA-OT 4.4 and 4.4.1, builds failed with an error from `dita-ot:relativize.strip-and-prefix()` when content pulled in with a same-file conref contained a cross-reference to a fragment-only URL, such as `href="#topic-id"`. This pattern worked in DITA-OT 3.x. URL handling for same-file references has been corrected so that these builds succeed and the cross-reference is written to the output as a same-file link. #4794, #4815
- In earlier versions, DITA-OT filtered and flagged each element using only the profiling attribute values authored on that element. The DITA specification requires the audience, platform, product, otherprops, rev, and props attributes (and specializations of props) to cascade, so filtering and flagging now use the cascaded values. With the default `cascade="merge"` setting, a child element is evaluated using its own values together with those of its ancestors, so content that was previously filtered out can now remain in the output. For example, if a parent has `product="x y"`, a child has `product="x"`, and a DITAVAL file excludes `x`, the child is now retained because its effective value includes `y`. To restore the earlier behavior, set `default.cascade = nomerge` in the `configuration.properties` file and remove any `cascade="merge"` settings from source maps, or set `cascade="nomerge"` on individual maps. #4807, #4808
- The pre-release DITA 2.0 grammar files have been updated to the latest beta files published by OASIS. The status and importance attributes have been added to the title element in the base grammar and to specializations of title in the technical content grammar files. In addition, the default values of the format and processing-role attributes on the ditavalref element are now fixed values. Anyone building or testing content against the DITA 2.0 preview grammar should update to pick up these changes. #4816
For additional information on the issues resolved since the previous release, see the 4.4.2 milestone and changelog on GitHub.
#### DITA-OT 4.4.1 released August 21, 2026
DITA Open Toolkit 4.4.2 is a maintenance release that includes the following bug fixes.
- In earlier versions, table entries with a scope attribute set to `row` or `col` were not rendered as header cells (th) in HTML5 output, and the scope value itself was not carried through to the generated markup. The table templates have been updated to promote these entries to header cells and preserve the scope value, improving accessibility for complex tables that rely on explicit header associations. #2962, #4776
- Several bundled dependencies have been updated to address reported CVEs. Jackson has been updated to version 2.21.4 to address CVE-2026-54512, and Logback and SLF4J have been updated to versions 1.5.37 and 2.0.18 to address CVE-2026-13006. DITA-OT is not known to be affected by either vulnerability, but the dependencies have been updated proactively so they are no longer flagged by CVE scanners. #4777, #4778, #4779, #4780
- The pre-release DITA 2.0 grammar files have been updated to the latest draft published by OASIS, which includes fixes and minor updates since the previous update. Anyone building or testing content against the DITA 2.0 preview grammar should update to pick up these changes. #4781
- In earlier versions, HTML5 templates in the `related-links:result-group` mode declared a return type of `element()`, even though the underlying logic could return no results. When a topic had no related links to display, this caused a runtime failure during processing. The template signatures in the concept, task, and related-links stylesheets have been corrected to `element()?` to allow an empty result, so processing no longer fails when there are no related links to render. #4747
For additional information on the issues resolved since the previous release, see the 4.4.1 milestone and changelog on GitHub.
#### DITA-OT 4.4 released January 31, 2026
DITA Open Toolkit Release 4.4 provides a new JSON log option and support for additional features in the upcoming DITA 2.0 standard, including the keytext and linktitle elements, new class attributes for navtitle, and new chunking code.
##### Preview DITA 2.0 updates
In addition to the DITA 2.0 preview support provided in DITA-OT 3.5 – 4.3, this release includes updated processing for the latest draft versions of the DITA 2.0 grammar files from OASIS.
- DITA-OT now supports the DITA 2.0 keytext element and implements the updated DITA 2.0 rules for generating key variable text. #4644 In DITA 2.0, the keytext element provides a more flexible way to define the text content for key references. When a key is defined with keytext, this content is used to populate key references that resolve to text. Key processing now determines the DITA version of the map that declared each key and applies the appropriate resolution rules. When you combine DITA 1.x and DITA 2.0 maps in a single publication: This approach allows you to gradually migrate content to DITA 2.0 without rewriting existing key definitions. However, mixing DITA versions in a single publication is not generally recommended.
  - Key references to keys defined in DITA 1.x maps use the keyword element for text resolution (as in previous versions).
  - Key references to keys defined in DITA 2.0 maps use the keytext element for text resolution (following the DITA 2.0 specification).
- Simple chunking cases in DITA 1.x maps can now be processed using the DITA 2.0 chunking module in compatibility mode. For example, a DITA 1.3 map with `chunk="to-content"` is now processed as if it used the DITA 2.0 `chunk="combine"` action. This refactoring improves reliability by leveraging the newer chunking code, which has fewer bugs than the legacy implementation. Note that this may change how splitting operations generate file names. #4600
- The DITAVAL outputclass attribute has been renamed to add-outputclass to match the DITA 2.0 specification. Support for the old attribute name is retained for backwards compatibility, but a DOTA014W warning message is now generated when the deprecated outputclass attribute is used. #4635
- DITA 2.0 chunk processing has been improved to support multiple operation tokens. This refactoring work lays the groundwork for future support of select tokens in DITA 2.0 chunk processing. #4711
- DITA-OT now supports the DITA 2.0 linktitle element and recognizes both the DITA 1.3 and DITA 2.0 class attributes for navtitle. When using a DITA 2.0 root map, the preprocessed map will contain both linktext (for DITA 1.3 compatibility) and linktitle (for DITA 2.0) elements. Plug-ins that handle navtitle or linktext may need to be updated to handle these new elements. #4734
- DITA 2.0 grammar files have been updated to the latest draft versions from OASIS (as of January 25, 2026). This update removes the state and unknown elements from the base grammar, changes the new outputclass attribute in DITAVAL to add-outputclass, and modifies how default values are set for title-role in the Alternative Titles RNG module, for improved editing experience. #4744 In the technical content grammar, several elements have been removed from the Glossary Entry module: glossAbbreviation glossAlternateFor glossPartOfSpeech glossProperty glossScopeNote glossShortForm glossStatus
DITA documents that reference the draft grammar files can be parsed, and where features overlap with DITA 1.3, those features will work as expected.
> **[NOTE]** Other new or revised features proposed for DITA 2.0 are not yet supported. Additional features will be implemented in future versions of DITA-OT as the specification evolves.
##### JSON logging
A new `--logger=json` option enables structured JSON log output for easier log processing and analysis. #4581
When logging to standard output, each line is a separate JSON object. When logging to a file, the output is formatted as a JSON array. This structured format simplifies integration with log aggregation tools and automated build pipelines that need to parse DITA-OT output programmatically.
##### Enhancements and changes
DITA Open Toolkit Release 4.4 includes the following enhancements and changes to existing features:
- In previous releases, DITAVAL `passthrough` actions in HTML5 transformations supported only simple (ungrouped) profiling attribute values. Passthrough support has been extended to profiling attribute groups. When an HTML5 `data-*` passthrough attribute is created for a value in a group, it is named after the group name. Per the DITA 2.0 specification, the att value of a `passthrough` action can match either a profiling attribute name or a group name, and ungrouped values belong to an implicit group named after the attribute. #4488, #4630
- HTML5 output now also supports passthrough for the importance attribute, allowing this metadata to be passed through to the output HTML for use in downstream processing or styling. #4742
- A new `--stacktrace` command-line option has been added to print the full Java stack trace when an error occurs. This option is useful for debugging and troubleshooting, and can help developers and support teams diagnose issues more quickly. By default, stack traces are no longer included in verbose logging output to reduce noise for end users. #4579
- The `--deliverable` option can now be specified multiple times on the command line to publish several deliverables from a project file in a single build. This allows you to select specific deliverables without publishing all deliverables defined in the project. #4583
- In HTML5 transformations, note bodies are rendered as div elements with `display: inline` applied to allow single-line note rendering for inline note content. A CSS comment has been added to the default stylesheets to explain this styling choice. #4629, #4631
- The keyref parser has been refactored to improve code quality and prepare for future feature additions. #4637
- Topic ID values are now cached during keyref resolution as a performance optimization. This cache is used for key definitions that point to a file without a topic ID in the fragment identifier. Key definitions that include a topic ID (such as `href="topic.dita#id"`) are not affected. #4638
- Several bundled dependencies have been upgraded to the latest versions:
  - Gradle has been updated to version 9.3. #4727, #4740
  - JUnit has been updated to version 6.0.2. #4740
  - Logback core has been updated to 1.5.19 to address a security vulnerability. #4743
  - Saxon has been updated to version 12.9, which includes minor bug fixes. #4712, #4739
  - XSpec has been upgraded to version 3.2.2, which improves XSLT test capabilities and now reports all failing tests in a file instead of just the first one. #4665
- Various internal code improvements have been made for better code quality, test coverage, and maintainability:
  - Test class names now consistently use a `Test` suffix #4657
  - File stream creation now uses the modern `Files` API #4663
  - Unit tests have been added for coderef processing #4664
  - Gradle build scripts have been refactored #4666
  - Debug output now includes task descriptions for XHTML builds #4672
  - Integration test result reporting has been improved #4673, #4676, #4677, #4678, #4679
  - Preprocessing modules have been refactored for better readability #4680, #4684
  - Test method naming conventions have been standardized #4690
  - General code refactoring for improved quality and performance #4718, #4724
  - A new directed graph data structure has been added to track dependencies between resources identified by URI. A generic rose tree data structure has also been added to replace earlier ad hoc implementations. #4685, #4716 These internal infrastructure improvements provide a foundation for more sophisticated link and dependency tracking between files and topics. The new `Graph` and `UriGraph` classes enable DITA-OT to model and traverse relationships between resources, which will support future enhancements to content processing and validation.
##### Bug fixes
DITA Open Toolkit Release 4.4 provides fixes for the following bugs:
- Earlier versions of DITA-OT threw a `NullPointerException` when using the `--root-chunk-override` option with the DITA 2.0 `combine` value. Chunk processing has been updated to handle this case correctly. #4036
- In previous releases, DITAVAL `passthrough` actions in HTML5 transformations were not applied to top-level (root) topic elements, even though they worked correctly for nested topics. The root-topic template has been updated to generate the expected `data-attname` passthrough attributes on the HTML5 body element. #4464, #4639
- Using the `--root-chunk-override=combine` option with DITA 2.0 content that contained xref elements caused a `NullPointerException` during link rewriting. Chunk processing has been updated to handle cross-references correctly. #4511
- Using the `--root-chunk-override=combine` option with DITA 2.0 content that contained tables caused a `SAXParseException` due to unbound namespace prefixes. The namespace prefix tracking has been fixed to ensure that internal attributes are correctly handled when links are inserted during chunk processing. #4513, #4738
- The Gradle build configuration has been updated to correctly locate the Node.js executable path on Windows systems. #4688
- When using a DITA 2.0 map schema, the navtitle element within topicref was ignored, causing navigation entries to be suppressed or flattened in HTML5 output. The transformation now matches both the DITA 1.3 and DITA 2.0 class values for navtitle. #4695
- Combine chunking for the root map in DITA 2.0 has been fixed. #4698
- The attribute stack in the force-unique filter and merge-map parser modules was not being correctly maintained, which could cause attributes to be incorrectly applied during processing. The stack management has been fixed to ensure attributes are properly tracked. #4705, #4706
- In XHTML and Eclipse Help output, trademark symbols in related links caused processing to fail because the `key()` function was called on an intermediate tree without a document node. This fix ports an earlier HTML5 correction to the XHTML transformation, passing the original root node as a tunnel parameter for key lookups. #4686, #4717
- From the initial public release of DITA-OT, section titles in HTML output have been styled with a CSS `color` property that set text color to black. This creates problems in inverted color schemes like dark mode themes, where section titles did not have sufficient contrast with the background. No other heading levels specify text color, so this version removes the color property to allow themes to modify section title color along with other headings and text. #4731
- The PDF2 parameter `outputFile.base` has been marked as deprecated. (Use `args.output.base` instead.) #4732, dita-ot/docs#648
- A stale reference to the deprecated `args.logdir` parameter has been removed from test code. This parameter was deprecated in DITA-OT 2.5 and removed in 3.4. #4733
##### Contributors
DITA Open Toolkit Release 4.4 includes code contributions by the following people:
1. Jarno Elovirta
2. Dávid Bertalan
3. Roger Sheen
4. Robert D. Anderson
5. Chris Papademetrious
6. Joshua Johnson
7. Julien Lacour
8. Guillaume Delory
9. Gregor Latuske
For the complete list of changes since the previous release, see the changelog on GitHub.
##### Documentation updates
The documentation for DITA Open Toolkit Release 4.4 provides corrections and improvements to existing topics, along with new information in the following topics:
- Arguments and options for the dita command
- DITA 2.0 preview support
- DITA-OT Day 2025 videos
- Logging build information
- Migrating to release 4.4
- Running the dita command from a Docker image
For additional information on documentation issues resolved in DITA Open Toolkit Release 4.4, see the 4.4 milestone in the documentation repository.
DITA Open Toolkit Release 4.4 includes documentation contributions by the following people:
1. Roger Sheen
2. Jarno Elovirta
3. Darrenn Jackson
4. Dávid Bertalan
5. Jeremy Jeanne
6. Lief Erickson
7. Stefan Jung
For the complete list of documentation changes since the previous release, see the changelog.
### Authoring formats
*In addition to standard DITA XML, DITA-OT supports several alternative input formats, including Markdown and the proposed XDITA, MDITA and HDITA authoring formats currently in development for Lightweight DITA.*
#### Standard DITA XML
*DITA Open Toolkit supports all released versions of the OASIS DITA specification, including 1.0, 1.1, 1.2, and 1.3. As of release 4.4, DITA-OT also provides an initial preview of features for the latest draft of the upcoming DITA 2.0 standard.*
The DITA specification “defines a set of document types for authoring and organizing topic-oriented information, as well as a set of mechanisms for combining, extending, and constraining document types.” The DITA 1.3 specification is the authoritative source of information on authoring DITA content in XML.
> **[TIP]** For details on how DITA Open Toolkit processes DITA XML content, see DITA specification support.
#### Markdown input
*Markdown is a lightweight markup language that allows you to write using an easy-to-read plain text format and convert to structurally valid markup as necessary.*
In the words of its creators:
DITA Open Toolkit allows you to use Markdown files directly in topic references and export DITA content as Markdown.
These features enable lightweight authoring scenarios that allow subject matter experts to contribute to DITA publications without writing in XML, and support publishing workflows that include DITA content in Markdown-based publishing systems.
##### Adding Markdown topics
In 2015, the original DITA-OT Markdown plug-in introduced a series of conventions to convert Markdown content to DITA, and vice-versa. This Markdown flavor was called Markdown DITA. The `markdown` format adds several complementary constructs to represent DITA content in Markdown, beyond those proposed for the MDITA format in the Lightweight DITA specification drafts.
> **[TIP]** For details on the differences in Markdown formats, see Markdown DITA syntax, MDITA syntax, and Format comparison.
To add a Markdown topic to a DITA publication, create a topic reference in your map and set the format attribute to `markdown` so the toolkit will recognize the source file as Markdown and convert it to DITA:
<?xml version="1.0" encoding="utf-8"?> <!DOCTYPE map PUBLIC "-//OASIS//DTD DITA Map//EN" "map.dtd"> <map> <topicref href="markdown-dita-topic.md" **format="markdown"**/> </map>
When you add Markdown topics to a DITA publication as described above, the content is temporarily converted to DITA in the background when generating other output formats like HTML or PDF, but the Markdown source files remain unchanged.
> **[TIP]** This approach is recommended in cases where simple content is authored collaboratively over multiple versions, as Markdown topics can be edited by a wide range of authors and combined as necessary with more complex content maintained in DITA XML.
##### Converting Markdown to DITA
In cases where the Markdown input is a one-off contribution, members of the DITA authoring team can use the Markdown file as raw material that is easily converted to DITA and enriched with conditional processing attributes, conkeyrefs or other more complex semantics that have no equivalent in limited formats like Markdown.
If you prefer to maintain this content in DITA in the future, you can generate DITA output by passing the `--format`=dita option on the command line.
This converts all input files (both DITA XML and Markdown) to Normalized DITA. You can then copy the generated DITA files from the output folder to your project and replace references to the Markdown topics with their DITA equivalents.
#### Preview support for Lightweight DITA
*DITA-OT provides preview support for the authoring formats proposed for Lightweight DITA, or “LwDITA”. The XDITA, MDITA and HDITA formats are alternative representations of DITA content in XML, Markdown and HTML5.*
> **[ATTENTION]** Since Lightweight DITA has not yet been released as a formal specification, the implementation for XDITA, MDITA and HDITA authoring formats is subject to change. Future versions of DITA Open Toolkit will be updated as LwDITA evolves.
##### XDITA
XDITA is the LwDITA authoring format that uses XML to structure information. XDITA is a subset of DITA, with new multimedia element types added to support interoperability with HTML5. XDITA is designed for users who want to write DITA content but who do not want (or need) the full power of DITA.
The XDITA parser included in the `org.lwdita` plug-in provides preliminary support for XDITA maps and XDITA topics.
To apply XDITA-specific processing to topics in an XDITA map or a full DITA 1.3 map, set the format attribute on a topicref to `xdita`:
<map> <topicref href="xdita-topic.xml" **format="xdita"**/> </map>
> **[TIP]** For examples of cross-format content sharing between topics in XDITA, HDITA, extended-profile MDITA, and DITA 1.3, see the LwDITA sample files in the DITA-OT installation directory under `plugins/org.oasis-open.xdita.v0_2_2/samples`.
##### MDITA
MDITA is the LwDITA authoring format based on Markdown. It is designed for users who want to write structured content with the minimum of overhead, but who also want to take advantage of the reuse mechanisms associated with the DITA standard and the multi-channel publishing afforded by standard DITA tooling.
Recent proposals for LwDITA include two profiles for authoring MDITA topics:
- The “Core profile” is based on GitHub-Flavored Markdown and includes elements that are common to many other Markdown implementations.
- The “Extended profile” borrows additional features from other flavors of Markdown to represent a broader range of DITA content with existing plain-text syntax conventions.
The MDITA parser included in the `org.lwdita` plug-in provides preliminary support for these profiles and additional Markdown constructs as described in the MDITA syntax.
To apply the stricter LwDITA-specific processing to Markdown topics, set the format attribute to `mdita`:
<map> <topicref href="mdita-topic.md" **format="mdita"**/> </map>
In this case, the first paragraph in the topic will be treated as a short description, for example, and additional metadata can be specified for the topic via a YAML front matter block.
> **[TIP]** For details on the differences in Markdown formats, see Markdown DITA syntax, MDITA syntax, and Format comparison.
##### HDITA
HDITA is the LwDITA authoring format based on HTML5, which is intended to support structured content authoring with tools designed for HTML authoring. HDITA also uses custom data attributes to provide interoperability with DITA.
The HDITA parser included in the `org.lwdita` plug-in provides preliminary support for these constructs.
To apply LwDITA-specific processing to HTML topics, set the format attribute to `hdita`:
<map> <topicref href="hdita-topic.html" **format="hdita"**/> </map>
> **[ATTENTION]** The HDITA map format is not yet supported. To include HDITA content, use an XDITA map or a DITA 1.3 map.
##### Using conditional processing in MDITA and HDITA
When you set up conditional processing in MDITA and HDITA, use the data-props attribute in the element that will have the conditional processing applied. In the `.ditaval` file, however, use the props attribute.
##### Converting lightweight formats to DITA XML
When you add LwDITA topics to a DITA publication, the content is temporarily converted to DITA in the background when generating other output formats like HTML or PDF, but the source files remain unchanged.
If you prefer to maintain this content in DITA in the future, you can generate DITA output by passing the `--format`=dita option on the command line.
This converts all input files (both LwDITA formats and DITA XML) to Normalized DITA. You can then copy the generated DITA files from the output folder to your project and replace references to the lightweight topics with their DITA equivalents.
### Output formats
*DITA Open Toolkit ships with several core transformations that convert DITA content to different output formats. Additional formats are available from the plug-in registry at dita-ot.org/plugins.*
> **[TIP]** For information on how to install other formats, see Extending DITA-OT with plug-ins.
#### PDF
*The pdf transformation generates output in Portable Document Format.*
This transformation was originally created as a plug-in and maintained outside of the main toolkit code. It was created as a more robust alternative to the demo PDF transformation in the original toolkit, and thus was known as PDF2. The plug-in was bundled into the default toolkit distribution with release 1.4.3.
To run the PDF transformation, set the `transtype` parameter to pdf, or pass the `--format`=pdf option to the `dita` command line.
```
dita --input=input-file --format=pdf
```
where:
- `input-file` is the DITA map or DITA file that you want to process.
#### HTML5
*The html5 transformation generates HTML5 output and a table of contents (TOC) file.*
The HTML5 output is always associated with the default DITA-OT CSS file (`commonltr.css` or `commonrtl.css` for right-to-left languages). You can use toolkit parameters to add a custom style sheet that overrides the default styles, or generate a nav element with a navigation TOC in topic pages.
To run the HTML5 transformation, set the `transtype` parameter to html5, or pass the `--format`=html5 option to the `dita` command line.
```
dita --input=input-file --format=html5
```
where:
- `input-file` is the DITA map or DITA file that you want to process.
#### Eclipse help
*The eclipsehelp transformation generates XHTML output, CSS files, and the control files that are needed for Eclipse help.*
In addition to the XHTML output and CSS files, this transformation returns the following files, where `mapname` is the name of the root map.
|File name|Description|
|-|-|
|`plugin.xml`|Control file for the Eclipse plug-in|
|`mapname.xml`|Table of contents|
|`index.xml`|Index file|
|`plugin.properties`||
|`META-INF/MANIFEST.MF`||
To run the Eclipse help transformation, set the `transtype` parameter to eclipsehelp, or pass the `--format`=eclipsehelp option to the `dita` command line.
```
dita --input=input-file --format=eclipsehelp
```
where:
- `input-file` is the DITA map or DITA file that you want to process.
#### HTML Help
*The htmlhelp transformation generates HTML output, CSS files, and the control files that are needed to produce a Microsoft Compiled HTML Help (.chm) file.*
In addition to the HTML output and CSS files, this transformation returns the following files, where `mapname` is the name of the root map.
|File name|Description|
|-|-|
|`mapname.hhc`|Table of contents|
|`mapname.hhk`|Sorted index|
|`mapname.hhp`|HTML Help project file|
|`mapname.chm`|Compiled HTML Help file [NOTE] The compiled file is only generated if the HTML Help Workshop is installed on the build system.|
To run the HTML Help transformation, set the `transtype` parameter to htmlhelp, or pass the `--format`=htmlhelp option to the `dita` command line.
```
dita --input=input-file --format=htmlhelp
```
where:
- `input-file` is the DITA map or DITA file that you want to process.
#### Markdown output
*Along with Markdown input, DITA-OT provides three transformation types to convert DITA content to Markdown, including the original syntax, GitHub-Flavored Markdown, and GitBook.*
These output formats can be used to feed DITA content into Markdown-based publishing systems, static site generators, or other workflows that lack the ability to process DITA XML.
Markdown output can be generated by passing one of the following transformation types to the `dita` command with the `--format` option:
- To publish Markdown DITA files, use the markdown format. Markdown DITA output includes a table of contents file based on the topic hierarchy in the root map. The `index.md` file links to each topic in a bulleted list with Markdown link syntax: `[link](destination)`.
- To generate GitHub-Flavored Markdown files, use the markdown_github format. Since the GitHub format does not support definition lists, they are converted to unordered lists with bold terms. Attribute blocks with IDs, class names, and other custom attributes are also omitted, as GitHub does not support Pandoc header attributes or PHP Markdown Extra special attributes.
- To publish GitHub-Flavored Markdown and generate a `SUMMARY.md` table of contents file for publication via GitBook or mdBook, use the markdown_gitbook format. Since GitBook includes built-in navigation for previous and next topics, the default settings for this format do not include child links in topic content. If you need related links, set args.rellinks to the desired link roles.
Run the `dita` command and set the value of the output `--format` option to the desired format, for example:
```
dita --input=input-file --format=markdown
```
where:
- `input-file` is the DITA map or DITA file that you want to process.
> **[ATTENTION]** The MDITA format is not yet supported when generating output. To publish DITA content to Markdown, use one of the formats listed above.
#### Normalized DITA
*The `dita` transformation generates normalized topics and maps from DITA input. The normalized output includes the results of DITA Open Toolkit pre-processing operations, which resolve map references, keys, content references, code references and push metadata back and forth between maps and topics.*
In comparison to the source DITA files, the normalized DITA files are modified in the following ways:
- References from one DITA map to another are resolved
- Map-based links, such as those generated by map hierarchy and relationship tables, are added to the topics.
- Link text is resolved.
- Map attributes that cascade are made explicit on child elements.
- Map metadata such as index entries and copyrights are pushed into topics.
- Topic metadata such as navigation titles, link text and short descriptions are pulled from topics into the map.
- XML comments are removed.
##### Applications
Normalized output may be useful in situations where post-processing of DITA content is required, but the downstream systems are limited in their ability to resolve DITA references.
> **[TIP]** You can also use the normalized DITA transformation to convert Markdown or Lightweight DITA formats to DITA XML. You can then copy the generated DITA files from the output folder to your project and replace references to the lightweight topics with their XML equivalents.
##### Generating normalized DITA output
Run the `dita` command and set the value of the output `--format` option to dita:
```
dita --input=input-file --format=dita
```
where:
- `input-file` is the DITA map or DITA file that you want to process.
#### XHTML
*The xhtml transformation generates XHTML output and a table of contents (TOC) file. This was the first transformation created for DITA Open Toolkit, and originally served as the basis for all HTML-based transformations.*
The XHTML output is always associated with the default DITA-OT CSS file (`commonltr.css` or `commonrtl.css` for right-to-left languages). You can use toolkit parameters to add a custom style sheet to override the default styles.
To run the XHTML transformation, set the `transtype` parameter to xhtml, or pass the `--format`=xhtml option to the `dita` command line.
```
dita --input=input-file --format=xhtml
```
where:
- `input-file` is the DITA map or DITA file that you want to process.
## Installing DITA Open Toolkit
*The DITA-OT distribution package can be installed on Linux, macOS, and Windows. It contains everything that you need to run the toolkit except for Java.*
- Ensure that you have a Java Runtime Environment (JRE) or Java Development Kit (JDK). DITA-OT 4.4 is designed to run on Java version 17 or later and built and tested with the Open Java Development Kit (OpenJDK). Compatible Java distributions are available from multiple sources: You can download Oracle distributions from oracle.com/java under commercial license. Eclipse Temurin is the free OpenJDK distribution available from adoptium.net. Free OpenJDK distributions are also provided by Amazon Corretto, Azul Zulu, and Red Hat. Java versions are also available via package managers such as Chocolatey, Homebrew, or SDKMAN!
- If you want to generate HTML Help, ensure that you have HTML Help Workshop installed. You can download the Help Workshop from web.archive.org.
1. Download the `dita-ot-4.4.2.zip` package from the project website at dita-ot.org/download.
2. Extract the contents of the package to the directory where you want to install DITA-OT. [NOTE] The documentation refers to this location as the DITA-OT installation directory, or `dita-ot-dir`.
3. Add the absolute path for the `bin` folder of the DITA-OT installation directory to the PATH environment variable. [TIP] This defines the necessary environment variable that allows the `dita` command to be run from any location on the file system without typing the path to the command.
### Prerequisite software
*The software that DITA-OT requires depends on the output formats you want to use.*
#### Software required for core DITA-OT processing
DITA-OT requires the following software applications: Java Development Kit (JDK) or Java Runtime Environment (JRE) DITA-OT 4.4 is designed to run on Java version 17 or later and built and tested with the Open Java Development Kit (OpenJDK). Compatible Java distributions are available from multiple sources: You can download Oracle distributions from oracle.com/java under commercial license. Eclipse Temurin is the free OpenJDK distribution available from adoptium.net. Free OpenJDK distributions are also provided by Amazon Corretto, Azul Zulu, and Red Hat. Java versions are also available via package managers such as Chocolatey, Homebrew, or SDKMAN! [NOTE] This is the *only* prerequisite that you need to install. All other required software is provided in the distribution package, including Apache Ant 1.10.15, Saxon 12.9, and ICU for Java 77.1.
#### Software required for specific transformations
Depending on the type of output that you want to generate, you might need the following applications: HTML Help Workshop Microsoft no longer provides the software required for generating Compiled HTML Help (.chm) files. You can download an archived copy of the HTML Help Workshop from the Internet Archive’s Wayback Machine at web.archive.org. XSL-FO processor Required for generating PDF output. Apache FOP (Formatting Objects Processor) 2.11 is included in the distribution package. You can download other versions from xmlgraphics.apache.org/fop. You can also use commercial FO processors such as Antenna House Formatter or RenderX XEP.
### Checking the DITA-OT version number
*You can determine the DITA Open Toolkit version number from a command prompt.*
1. Open a command prompt or terminal session.
2. Issue the following command: `dita` `--version`
The DITA-OT version number appears on the console:
```
DITA-OT version 4.4.2
```
### First build with the dita command
*You can publish output using the `dita` command-line tool. Build parameters can be specified on the command line, with `.properties` files, or in project files that define multiple deliverables.*
The DITA-OT client is a command-line tool with no graphical user interface. To verify that your installation works correctly, you can build the HTML version of the documentation you are reading now.
1. Open a terminal window by typing the following in the search bar: Linux or macOS  Type Terminal. Windows Type Command Prompt.
2. Change directories to the `docsrc/samples` subfolder of the DITA-OT installation directory: `cd` `dita-ot-dir/docsrc/samples`
3. At the command-line prompt, enter the following command: `dita` `--project`=`project-files/html.xml` The HTML version of the documentation is generated in the `docsrc/samples/out` folder.
Most builds require you to specify more options than are described in this topic. For more information, see Publishing with the `dita` command.
### Installing DITA-OT via Homebrew
*An alternative installation method can be used to install DITA-OT via Homebrew, one of the most popular open-source package managers on macOS and Linux.*
The steps below assume you have already installed Homebrew according to the instructions at brew.sh.
> **[TIP]** Verify that your PATH environment variable begins with the `bin` subfolder of the Homebrew installation directory [^1] to ensure that Homebrew-installed software takes precedence over any programs of the same name elsewhere on the system.
1. Update Homebrew to make sure the latest package formulas are available on your system: $ `brew update` Already up-to-date. Homebrew responds with a list of any new or updated formulæ.
2. Check the version of DITA-OT that is available from Homebrew: $ `brew info dita-ot` dita-ot: stable 4.4.2 DITA Open Toolkit is an implementation of the OASIS DITA specification https://www.dita-ot.org/ /opt/homebrew/Cellar/dita-ot/4.4.2 (`number of files`, `package size`) * Poured from bottle using the formulae.brew.sh API on `YYYY-MM-DD` at `hh:mm:ss` From: https://github.com/Homebrew/homebrew-core/blob/master/Formula/dita-ot.rb License: Apache-2.0 ==> Dependencies Required: openjdk ✔ The version of the DITA-OT formula is shown, along with basic information on the package.
3. Install the `dita-ot` package: $ `brew install dita-ot` Downloading… Homebrew will automatically download the latest version of the toolkit, install it in a subfolder of the local package Cellar and symlink the `dita` command to the `bin` subfolder of the Homebrew installation directory.
4. Verify the installation: $ `which dita` /opt/homebrew/bin/dita The response confirms that the system will use the Homebrew-installed version of DITA-OT.
5. Check the DITA-OT version number: $ `dita` `--version` DITA-OT version 4.4.2 The DITA-OT version number appears on the console.
You can now run the `dita` command to transform DITA content.
## Publishing DITA content
*You can use the `dita` command, Ant, or the Java API to publish DITA content to other formats, or build output from a containerized environment such as Docker or GitHub Actions.*
### Publishing with the dita command
*You can publish output using the `dita` command-line tool. Build parameters can be specified on the command line, with `.properties` files, or in project files that define multiple deliverables.*
1. At the command-line prompt, enter the following command: `dita` `--input`=`input-file` `--format`=`format` [`options`] where: `input-file` is the DITA map or DITA file that you want to process. `format` is the output format (transformation type). This argument corresponds to the common parameter transtype. Use the same values as for the `transtype` build parameter, for example html5 or pdf. You can create plug-ins to add new output formats; by default, the following values are available: dita eclipsehelp html5 htmlhelp markdown, markdown_gitbook, and markdown_github pdf xhtml [TIP] See Output formats for sample command line syntax and more information on each transformation. [`options`] include the following optional build parameters: `--debug` `-d` Debug logging prints considerably more additional information. The debug log includes all information from the verbose log, plus details on Java classes, additional Ant properties and overrides, pre-processing filters, parameters, and stages, and the complete build sequence. Debug logging requires additional resources and can slow down the build process, so it should only be enabled when further details are required to diagnose problems. `--filter`=`files` Specifies filter file(s) used to include, exclude, or flag content. Relative paths are resolved against the current directory and internally converted to absolute paths. [NOTE] To specify multiple filter files, use the system path separator character to delimit individual file paths (semicolon ‘`;`’ on Windows, and colon ‘`:`’ on macOS and Linux) and wrap the value in quotes: `--filter="filter1.ditaval;filter2.ditaval;filter3.ditaval"` As of DITA-OT 3.6, the `--filter` option can also be passed multiple times: `--filter=filter1.ditaval --filter=filter2.ditaval --filter=filter3.ditaval` DITAVAL files are evaluated in the order specified, so conditions specified in the first file take precedence over matching conditions specified in later files, just as conditions at the start of a DITAVAL document take precedence over matching conditions later in the same document. `--help` `-h` Print a list of available arguments, options, and subcommands. `--logfile`=`file` `-l` `file` Write logging messages to a file. [NOTE] If processing is successful, nothing is written to the log, so the file will be empty if there are no errors or warnings. To include informational messages in the log, add the `--verbose` option (or `-v`). `--logger`=`json` Generate a structured log in JSON format. Each log message generates a JSON object on its own line. JSON logging disables colored output. If log is written to a file with `--logfile`, the log will be generated as a JSON array where each log message is a JSON object as an array item. `--no-color` By default, DITA-OT prints certain log messages to the console in color. In terminal environments that do not support colored output, the ANSI color escape codes will be shown instead. To deactivate colored output, pass the `--no-color` option to the `dita` command, or set the `TERM=dumb` or `NO_COLOR` environment variables. `--output`=`dir` `-o` `dir` Specifies the path of the output directory; the path can be absolute or relative to the current directory. This option corresponds to the common parameter output.dir. By default, the output is written to the `out` subdirectory of the current directory. `--parameter`=`value` `-D``parameter`=`value` Specify a value for a DITA-OT or Ant build parameter. The GNU-style `--parameter`=`value` form is only available for parameters that are configured in the plug-in configuration file; the Java-style `-D` form can also be used to specify additional non-configured parameters or set system properties. Parameters not implemented by the specified transformation type or referenced in a `.properties` file are ignored. [TIP] If you are building in different environments where the location of the input files is not consistent, set args.input.dir with the `dita` command and reference its value with `${args.input.dir}` in your `.properties` file. `--propertyfile`=`file` Use build parameters defined in the referenced `.properties` file. Build parameters specified on the command line override those set in the `.properties` file. `--repeat`=`N` Repeat the transformation `N` number of times. This option can be used by plug-in developers to measure performance. To run a conversion five times, for example, use `--repeat`=5. The duration of each execution will appear in the console when the final transformation is complete. $ `dita` `--input`=`path/to/sample.ditamap` `--format`=html5 \ `--repeat`=5 1 11281ms 2 4132ms 3 3690ms 4 4337ms 5 3634ms `--resource`=`file` `-r` `file` Specifies resource files. This argument corresponds to the common parameter args.resources. Resource files can be used to convert partial documentation sets by processing input with additional information. For example, to process a single topic file with a map that contains key definitions, use a command like this: `dita` `--input`=`topic.dita` `--resource`=`keys.ditamap` `--format`=html5 To convert a chapter map to HTML5 and insert related links from relationship tables in a separate map, use: `dita` `--input`=`chapter.ditamap` `--resource`=`reltables.ditamap` `--format`=html5 `--stacktrace` When processing fails on an error condition, Java stack trace is printed for debugging. Only applies when `--verbose` or `--debug` options are set. `--temp`=`dir` `-t` `dir` Specifies the location of the temporary directory. This option corresponds to the common parameter dita.temp.dir. The temporary directory is where DITA-OT writes intermediate files that are generated during the transformation process. `--theme`=`file` Publish PDF output with a theme configuration file. For more information, see PDF themes. `--verbose` `-v` Verbose logging prints additional information to the console, including directory settings, effective values for Ant properties, input/output files, and informational messages to assist in troubleshooting. If processing is successful, nothing is printed in the terminal window. The built output is written to the specified output directory (by default, in the `out` subdirectory of the current directory).
For example, from `dita-ot-dir/docsrc`, run:
`dita` `--input`=`userguide.ditamap` `--format`=html5 \ `--output`=`out/docs-html5` \ `--args.input.dir`=`/absolute/path/to/dita-ot-dir/docsrc` \ `--propertyfile`=`properties/docs-build-html5.properties`
This builds `userguide.ditamap` to HTML5 output in `out/docs-html5` using the following additional parameters specified in the `properties/docs-build-html5.properties` file:
# Copy the custom .css file to the output directory: args.copycss = yes # Custom .css file used to style output: args.css = dita-ot-doc.css # Location of the copied .css file relative to the output: args.csspath = css # Directory that contains the custom .css file: args.cssroot = ${args.input.dir}/resources # Generate headings for sections within task topics: args.gen.task.lbl = YES # File that contains the running header content: args.hdr = ${args.input.dir}/resources/header.xml # Which related links to include in the output args.rellinks = noparent # Skip Table of Contents file generation: html5.toc.generate = no # Generate a partial navigation TOC in topic pages: nav-toc = partial
Usually, you will want to specify a set of reusable build parameters in a `.properties` file, or or create a project file that defines multiple deliverables.
#### Setting parameters with .properties files
*DITA builds usually require a set of parameters that don’t change frequently. You can define these settings in a `.properties` file, and reference it when building output with the `dita` command. You can override any of the properties by specifying them as command-line arguments.*
##### About .properties files
A `.properties` file is a text file that enumerates one or more name-value pairs, one per line, in the format `name = value`. The `.properties` filename extension is customarily used, but is not required.
- Lines beginning with the `#` character are comments.
- Properties specified as arguments of the `dita` command override those set in `.properties` files. [RESTRICTION] For this reason, `args.input` and `transtype` can’t be set in the `.properties` file.
- If you specify the same property more than once, the last instance is used.
- Properties not used by the selected transformation type are ignored.
- Properties can reference other property values defined elsewhere in the `.properties` file or passed by the `dita` command. Use the Ant `${property.name}` syntax.
- You can set properties not only for the default DITA-OT transformation types, but also for custom plugins.
1. Create your `.properties` file. [TIP] Copy `dita-ot-dir/docsrc/samples``/properties/template.properties`; this template describes each of the properties you can set. For example: # Directory that contains the custom .css file: args.cssroot = ${args.input.dir}/css/ # Custom .css file used to style output: args.css = style.css # Copy the custom .css file to the output directory: args.copycss = yes # Location of the copied .css file relative to the output: args.csspath = branding # Generate a full navigation TOC in topic pages: nav-toc = full
2. Reference your `.properties` file with the `dita` command when building your output. `dita` `--input`=`my.ditamap` `--format`=html5 `--propertyfile`=`my.properties`
3. If needed, pass additional arguments to the `dita` command to override specific build parameters. For example, to build output once with draft and required-cleanup content: `dita` `--input`=`my.ditamap` `--format`=html5 `--propertyfile`=`my.properties` \ `--args.draft`=yes [TIP] If you are building in different environments where the location of the input files is not consistent, set args.input.dir with the `dita` command and reference its value with `${args.input.dir}` in your `.properties` file.
#### Migrating Ant builds to the dita command
*DITA-OT still supports Ant builds, but the `dita` command offers a simpler command interface, sets all required environment variables, and allows you to run DITA-OT without setting up anything beforehand.*
Building output with the `dita` command is often easier than using Ant. In particular, you can use `.properties` files to specify sets of parameters for each build, or create a project file that defines multiple deliverables at once.
You can include the `dita` command in shell scripts to perform multiple builds.
> **[TIP]** Add the absolute path for the `bin` folder of the DITA-OT installation directory to the PATH environment variable to run the `dita` command from any location on the file system without typing the path.
1. In your Ant build file, identify the properties set in each build target. [NOTE] Some build parameters might be specified as properties of the project as a whole. You can refer to a build log to see a list of all properties that were set for the build.
2. Create a `.properties` file for each build and specify the needed build parameters, one per line, in the format `name = value`.
3. Use the `dita` command to perform each build, referencing your `.properties` with the `--propertyfile`=`file` option.
##### Example: Ant build
Prior to DITA-OT 2.0, an Ant build like this was typically used to define the properties for each target.
Sample build file: `build-chm-pdf.xml` <?xml version="1.0" encoding="UTF-8"?> <project name="build-chm-pdf" default="all" basedir="."> <property name="dita.dir" location="${basedir}/../../.."/> <target name="all" description="build CHM and PDF" depends="chm,pdf"/> <target name="chm" description="build CHM"> <ant antfile="${dita.dir}/build.xml"> <property name="args.input" location="../sequence.ditamap"/> <property name="transtype" value="htmlhelp"/> <property name="output.dir" location="../out/chm"/> <property name="args.gen.task.lbl" value="YES"/> </ant> </target> <target name="pdf" description="build PDF"> <ant antfile="${dita.dir}/build.xml"> <property name="args.input" location="../taskbook.ditamap"/> <property name="transtype" value="pdf"/> <property name="output.dir" location="../out/pdf"/> <property name="args.gen.task.lbl" value="YES"/> <property name="args.rellinks" value="nofamily"/> </ant> </target> </project>
##### Example: .properties files with dita command
The following `.properties` files and `dita` commands are equivalent to the example Ant build.
Sample `.properties` file: `dita-ot-dir/docsrc/samples``/properties/chm.properties`
output.dir = out/chm args.gen.task.lbl = YES
Sample `.properties` file: `dita-ot-dir/docsrc/samples``/properties/pdf.properties`
output.dir = out/pdf args.gen.task.lbl = YES args.rellinks = nofamily
Sample `dita` command sequence:
```
dita --input=sequence.ditamap --format=htmlhelp \
     --propertyfile=properties/chm.properties
dita --input=taskbook.ditamap --format=pdf \
     --propertyfile=properties/pdf.properties
```
##### Example: Call the dita command from an Ant build
In some cases, you might still want to use an Ant build to implement some pre- or post-processing steps, but also want the convenience of using the `dita` command with `.properties` files to define the parameters for each build. This can be accomplished with Ant’s exec task.
This example defines a dita-cmd Ant macro:
<macrodef name="dita-cmd"> <attribute name="input"/> <attribute name="format"/> <attribute name="propertyfile"/> <sequential> <!-- For Unix run the DITA executable--> <exec taskname="dita-cmd" executable="${dita.dir}/bin/dita" osfamily="unix" failonerror="true"> <arg value="--input"/> <arg value="@{input}"/> <arg value="--format"/> <arg value="@{format}"/> <arg value="--propertyfile"/> <arg value="@{propertyfile}"/> </exec> <!-- For Windows run DITA from a DOS command --> <exec taskname="dita-cmd" dir="${dita.dir}/bin" executable="cmd" osfamily="windows" failonerror="true"> <arg value="/C"/> <arg value="dita --input @{input} --format @{format} --propertyfile=@{propertyfile}"/> </exec> </sequential> </macrodef>
You can use this macro in your Ant build to call the `dita` command and pass the `input`, `format` and `propertyfile` parameters as follows: <dita-cmd input="sample.ditamap" format="pdf" propertyfile="sample.properties"/>
This approach allows you to use Ant builds to perform additional tasks at build time while allowing the `dita` command to set the classpath and ensure that all necessary JAR libraries are available.
> **[NOTE]** The attributes defined in the Ant macro are required and must be supplied each time the task is run. To set optional parameters in one build (but not another), use different `.properties` files for each build.
Sample build file: `build-chm-pdf-hybrid.xml`
<?xml version="1.0" encoding="UTF-8"?> <project name="build-chm-pdf-hybrid" default="all" basedir="."> <description>An Ant build that calls the dita command</description> <include file="dita-cmd.xml"/><!-- defines the <dita-cmd> macro --> <target name="all" depends="pre,main,post"/> <target name="pre"> <description>Pre-processing steps</description> </target> <target name="main"> <description>Build the CHM and PDF with the dita command</description> <property name="absolute.path.base" location="../"/> <dita-cmd input="${absolute.path.base}/sequence.ditamap" format="htmlhelp" propertyfile="${absolute.path.base}/properties/chm.properties" /> <dita-cmd input="${absolute.path.base}/taskbook.ditamap" format="pdf" propertyfile="${absolute.path.base}/properties/pdf.properties" /> </target> <target name="post"> <description>Postprocessing steps</description> </target> </project>
#### Publishing with project files
*DITA-OT project files allow you to publish multiple deliverables at once. Each deliverable specifies a re-usable source `context` that groups the maps or topics you want to publish, an `output` folder, and a `publication` format (such as HTML, or PDF) with transformation parameters.*
##### About project files
Project files may be defined in one of three formats: XML, JSON, or YAML. The XML format can be validated with a RELAX NG schema provided in the `resources` folder of the DITA-OT installation (`project.rnc`).
> **[NOTE]** The XML project file format is the normative version provided for interoperability with existing XML-based toolchains. The JSON and YAML versions are alternative compact formats that are easier to read and write, but otherwise equivalent to the XML syntax.
Whereas `.properties` files can only be used to set parameters, project files go further, allowing you to define multiple deliverables with separate input files and output folders and formats for each publication. A project file can also refer to other project files with `include` statements. Deliverables, contexts, and publications can either be entirely self-contained, or reference others with `idref` attributes, so you can re-use common configuration structures across (and within) projects.
Another advantage of project files over `.properties` files is that they allow you to specify paths relative to the project file, even for parameters that require absolute paths, such as: `args.cssroot` `args.ftr` `args.hdf` `args.hdr`
##### Syntax
Though the exact syntax differs slightly, the basic structure of project files is similar in all supported formats.
The following settings can be defined for each `deliverable`:
- a source `context` that may include: an `id` that allows you to refer to this context from other contexts or projects an `idref` that refers to another context a series of `input` files (the DITA maps or topics you want to publish) a `profile` with a series of DITAVAL files used to filter the content of all publications in the deliverable
- an `output` location (relative to the CLI `--output` directory)
- a `publication` type that defines: an `id` that allows you to refer to this publication from other publications or projects an `idref` that refers to another publication a `transtype` that specifies an output format (such as HTML, or PDF) a series of `param` elements, with any parameters to set for this transformation type, specified via `name` and either `href`, `path`, or `value` a `profile` with any additional DITAVAL files used to filter the content of the publication (in addition to any filters defined in the map context) Parameters defined in a publication can override those in other publications that are referenced via `idref`. Sample project file with publication parameter overrides: `dita-ot-dir/docsrc/samples``/project-files/param-override.xml` <project xmlns="https://www.dita-ot.org/project"> <publication transtype="html5" id="common-html5"> <param name="nav-toc" value="partial"/> </publication> <deliverable> <context> <input href="root.ditamap"/> </context> <output href="./out"/> <publication idref="common-html5"> <param name="nav-toc" value="full"/> <!-- override common HTML publication --> </publication> </deliverable> </project>
> **[TIP]** Use `href` for web addresses and other resources that should resolve to an absolute URI. Relative references are resolved using the project file as a base directory. Use `path` for parameters that require an absolute value, like `args.cssroot`. Paths may be defined relative to the project file, but are always expanded to an absolute system path. Use `value` to define strings and relative values for properties like `args.csspath`, which is used to describe a relative path in the output folder. String values are passed as is.
##### Project filtering
As of DITA-OT 4.0, you can add DITAVAL filters to both contexts and publications. If a set of filter conditions applies to most or all of your deliverables, then it should probably be defined in a publication, rather than in contexts.
For example, consider a case with 100 maps that have multiple product variants, but every one of which is published in two audience conditions (internal or external). If audience is varied in publications, the structure is orthogonal and well-organized:
![Sample filtering scenario](d10729e11852)
1. Create a project file to define the deliverables in your publication project. For example: Sample project file for PDF output: `dita-ot-dir/docsrc/samples``/project-files/pdf.xml` <?xml version="1.0" encoding="UTF-8"?> <?xml-model href="https://www.dita-ot.org/rng/project.rnc" type="application/relax-ng-compact-syntax"?> <project xmlns="https://www.dita-ot.org/project"> <deliverable id="pdf"> <context name="User Guide"> <input href="../../userguide-book.ditamap"/> </context> <output href="."/> <publication transtype="pdf2"> <param name="args.chapter.layout" value="BASIC"/> <param name="args.gen.task.lbl" value="YES"/> <param name="include.rellinks" value="#default external"/> <param name="outputFile.base" value="userguide"/> <param name="theme" path="../themes/dita-ot-docs-theme.yaml"/> <profile> <ditaval href="../../resources/pdf.ditaval"/> </profile> </publication> </deliverable> </project>
2. Pass your project file to the `dita` command to build output. `dita` `--project`=`pdf.xml`
3. If needed, pass additional arguments to the `dita` command to override specific build parameters. For example, to build output once with draft and required-cleanup content: `dita` `--project`=`pdf.xml` `--args.draft`=yes
4. If your project contains multiple deliverables, you can pass the `--deliverable` option to generate output for a single deliverable ID. `dita` `--project`=`all.xml` `--deliverable`=htmlhelp
##### Sample XML project files
*DITA-OT includes sample XML project files that can be used to define a publication project. The XML format can be validated with a RELAX NG schema provided in the `resources` folder of the DITA-OT installation (`project.rnc`).*
Project files can be designed in a modular fashion to create reusable configuration structures that allow you to define settings in one file and refer to them in other projects to publish multiple deliverables at once.
For example, `dita-ot-dir/docsrc/samples``/project-files/html.xml` defines a single HTML deliverable.
![Sample project file for HTML output](d10729e12042)
This file can be used to generate the HTML version of the DITA-OT documentation by running the following command from the `docsrc` folder of the DITA-OT installation directory:
```
dita --project=samples/project-files/html.xml
```
The project file for HTML output imports the common `html` context from a shared project context defined in the `dita-ot-dir/docsrc/samples``/project-files/common.xml` file, which includes the input map file and the DITAVAL file used to filter the output.
![Sample shared context for HTML-based output](d10729e12081)
The same common `html` context is also referenced in the project file for HTMLHelp output, as illustrated in `dita-ot-dir/docsrc/samples``/project-files/htmlhelp.xml`.
![Sample project file for HTMLHelp output](d10729e12103)
The `dita-ot-dir/docsrc/samples``/project-files/pdf.xml` file defines a single PDF deliverable.
![Sample project file for PDF output](d10729e12122)
This file can be used to generate the PDF version of the DITA-OT documentation by running the following command from the `docsrc` folder of the DITA-OT installation directory:
```
dita --project=samples/project-files/pdf.xml
```
The `dita-ot-dir/docsrc/samples``/project-files/distribution-docs.xml` file includes both the HTML and PDF projects as follows:
```xml normalize-space show-whitespace
<project xmlns="https://www.dita-ot.org/project">
  <include href="html.xml"/>
  <include href="pdf.xml"/>
</project>
```
To build both the HTML and PDF versions of the documentation as included in the distribution package, run the following command from the `docsrc` folder of the DITA-OT installation directory:
```
dita --project=samples/project-files/distribution-docs.xml
```
The `dita-ot-dir/docsrc/samples``/project-files/all.xml` file includes all three project deliverables as follows:
```xml normalize-space show-whitespace
<project xmlns="https://www.dita-ot.org/project">
  <include href="html.xml"/>
  <include href="htmlhelp.xml"/>
  <include href="pdf.xml"/>
</project>
```
##### Sample JSON project files
*DITA-OT includes sample project files in JSON format that can be used to define a publication project. Like the XML project samples, the sample JSON files illustrate how deliverables can be described for use in publication projects. The JSON samples are functionally equivalent to their XML and YAML counterparts, with minor adaptations to JSON file syntax.*
Project files can be designed in a modular fashion to create reusable configuration structures that allow you to define settings in one file and refer to them in other projects to publish multiple deliverables at once.
For example, `dita-ot-dir/docsrc/samples``/project-files/html.json` defines a single HTML deliverable.
![Sample project file for HTML output](d10729e12252)
This file can be used to generate the HTML version of the DITA-OT documentation by running the following command from the `docsrc` folder of the DITA-OT installation directory:
```syntax-bash
dita --project=samples/project-files/html.json
```
The project file for HTML output imports the common `html` context from a shared project context defined in the `dita-ot-dir/docsrc/samples``/project-files/common.json` file, which includes the input map file and the DITAVAL file used to filter the output.
![Sample shared context for HTML-based output](d10729e12291)
##### Sample YAML project files
*DITA-OT includes sample project files in YAML format that can be used to define a publication project. Like the XML project samples, the sample YAML files illustrate how deliverables can be described for use in publication projects. The YAML samples are functionally equivalent to their XML and JSON counterparts, with minor adaptations to YAML file syntax.*
Project files can be designed in a modular fashion to create reusable configuration structures that allow you to define settings in one file and refer to them in other projects to publish multiple deliverables at once.
For example, `dita-ot-dir/docsrc/samples``/project-files/html.yaml` defines a single HTML deliverable.
![Sample project file for HTML output](d10729e12361)
This file can be used to generate the HTML version of the DITA-OT documentation by running the following command from the `docsrc` folder of the DITA-OT installation directory:
```
dita --project=samples/project-files/html.yaml
```
The project file for HTML output imports the common `html` context from a shared project context defined in the `dita-ot-dir/docsrc/samples``/project-files/common.yaml` file, which includes the input map file and the DITAVAL file used to filter the output.
![Sample shared context for HTML-based output](d10729e12400)
### Running the dita command from a Docker image
*Docker is a platform used to build, share, and run portable application containers. As of version 3.4, the DITA-OT project provides an official Docker container image that includes everything you need to run the toolkit and publish DITA content from a containerized environment.*
#### About application containers
Using containers to deploy applications isolates software from its environment to ensure that it works consistently despite any differences in the host operating system, for example.
Docker containers are designed as stateless machines that can be quickly created and destroyed, started and stopped. Each Docker image provides its own private filesystem that includes only the code required to run the application itself — it is not intended for persistent data storage.
When a container is stopped, any changes made within the container are lost, so source files and generated output should be stored outside the container. These resources are attached to the container by mounting directories from the host machine.
> **[IMPORTANT]** If you use Podman to manage and run your containers, you must substitute podman --userns=keep-id:uid=`UID`,gid=`GID` for the `docker` command in the instructions below. For DITA-OT versions 4.2.3 and earlier, both `UID` and `GID` are 1000. For all later DITA-OT versions, both values are 1001.
To run the DITA-OT image, you will need to install Docker and be able to access the GitHub Container Registry. To download Docker Desktop, you may be prompted to sign in with your Docker ID (or sign up to create one).
1. Install Docker for your operating system.
  - Install Docker Desktop on Windows
  - Install Docker Desktop on Mac
  - On macOS, you can also install Docker Desktop via Homebrew: $ `brew` install homebrew/cask/docker Downloading…
  - When you first run the Docker Desktop application, you may be prompted to grant privileged access to allow Docker to install its networking components and links to the Docker apps. Grant this access and accept the service agreement to proceed.
  - On Linux, install Docker Community Edition (CE) via your operating system’s package manager, for example: $ `sudo` apt-get install docker-ce
2. To build output, map a host directory to a container volume and specify options for the `dita` command. $ `docker` run --rm \ -v /Users/`username`/source:/src ghcr.io/dita-ot/dita-ot:4.4.2 \ -i /src/input.ditamap \ -o /src/out \ -f html5 -v This command sequence specifies the following options: -v mounts the `source` subfolder of your home directory and binds it to the `/src` volume in the container -i specifies the `input.ditamap` file in your `source` folder as the input map file -o writes the output to `source/out` -f sets the output format to HTML5, and -v displays build progress messages with verbose logging On Windows, if your `Users` directory is on the `C:\` drive, use `/c/Users/…` to map the host directory: > C:\Users\username> `docker` run --rm ^ -v /c/Users/`username`/source:/src ghcr.io/dita-ot/dita-ot:4.4.2 ^ -i /src/input.ditamap ^ -o /src/out ^ -f html5 -v [NOTE] The DITA-OT container image uses the `ENTRYPOINT` instruction to run the `dita` command from the `/opt/app/bin/` directory of the container automatically, so you there’s no need to include the `dita` command itself, only the arguments and options you need to publish your content.
#### Installing plug-ins in a Docker image
*To install custom plug-ins or make other changes based on the DITA-OT parent image, you can create your own `Dockerfile` and specify the official DITA-OT image as the basis for your image.*
Each subsequent declaration in the Dockerfile modifies this parent image, so you can start with the official image, and add custom plug-ins or other commands as required to create a custom Docker image that includes everything you need to publish your content.
1. Create a new `Dockerfile` and specify the official DITA-OT image in the `FROM` directive. # Use the latest DITA-OT image ↓ as parent: FROM ghcr.io/dita-ot/dita-ot:4.4.2
2. You can extend your image with a `RUN` declaration that runs the `dita` command from the container to install a custom plug-in, and specify the filename or URL of the plug-in’s distribution ZIP file. # Install a custom plug-in from a remote location: RUN dita install https://github.com/dita-bootstrap/dita-bootstrap.html/archive/master.zip
3. You can also install custom plug-ins from the main DITA-OT plug-in registry at dita-ot.org/plugins, or from your company plug-in registry. # Install from the registry at dita-ot.org/plugins: RUN dita install org.dita-community.pdf-page-break
The `docsrc/samples` folder in the DITA-OT installation directory contains a complete example:
![Sample Dockerfile with custom plug-ins: dita-ot-dir/docsrc/samples/docker/Dockerfile](d10729e12808)
##### Building a new image
You can build a Docker image from this example by running the following command from the `dita-ot-dir/docsrc/samples` directory:
```syntax-bash
$ docker image build -t sample-docker-image:1.0 docker/
[+] Building 81.5s (4/6)
 => [internal] load build definition from Dockerfile                                                                                                                          0.0s
 => => transferring dockerfile: 367B                                                                                                                                          0.0s
 => [internal] load .dockerignore                                                                                                                                             0.0s
 => => transferring context: 2B                                                                                                                                               0.0s
 => [internal] load metadata for ghcr.io/dita-ot/dita-ot:4.4.2
 => [1/3] FROM ghcr.io/dita-ot/dita-ot:4.4.2@sha256:<hash>
 => => resolve ghcr.io/dita-ot/dita-ot:4.4.2@sha256:<hash>
Step 2/3 : RUN dita --install https://github.com/infotexture/dita-bootstrap/archive/master.zip
 ---> Running in d510f874cae0
Added net.infotexture.dita-bootstrap
Removing intermediate container d510f874cae0
 ---> 63deb8e15b5b
Step 3/3 : RUN dita --install org.dita-community.pdf-page-break
 ---> Running in b4ef2fcad916
Added org.dita-community.pdf-page-break
Removing intermediate container b4ef2fcad916
 ---> 402885636b7f
Successfully built 402885636b7f
Successfully tagged sample-docker-image:1.0
```
Docker steps through each instruction in the Dockerfile to build the sample image. In this case, the `dita` command provides feedback on each installed plug-in.
##### Running the new container
You can then start a container based on your new image:
```syntax-bash
$ docker container run --rm \
  -v /path/to/dita-ot-dir/docsrc:/src sample-docker-image:1.0 \
  -i /src/userguide.ditamap \
  -o /src/out/dita-bootstrap \
  -f html5-bootstrap -v
```
This command sequence specifies the following options: -v mounts the `docsrc` subfolder of the DITA-OT directory on your host machine and binds it to the `/src` volume in the container -i specifies `dita-ot-dir/docsrc``/userguide.ditamap` as the input map file -o writes the output to `dita-ot-dir/docsrc``/out/dita-bootstrap` -f sets the output format to the Bootstrap template, and -v displays build progress messages with verbose logging
When the build is finished, you should find a copy of the DITA-OT documentation under `dita-ot-dir/docsrc``/out/dita-bootstrap`, styled with the basic Bootstrap template from the custom plug-in.
### Running the dita command from a GitHub Action
*GitHub Actions are a CI/CD workflow mechanism attached to GitHub. Each action is an individual unit of functionality that can be combined with other GitHub Actions to create workflows, which are triggered in response to certain GitHub events. As of version 3.6.1, the DITA-OT project provides an official dita-ot-action that can be used as a step within a GitHub workflow to publish documentation as part of your CI/CD pipeline.*
#### About GitHub Actions
GitHub Actions can automate tasks such as document generation as part of your software development life cycle. GitHub Actions are event-driven, allowing a series of tasks to run one after another when a specified event has occurred.
Each step is an individual atomic task that can run commands in a job. A step can be either an action or a shell command. Each step in a job executes on the same runner, allowing the actions in that job to share data with each other, therefore files generated through the `dita-ot-build` action can be archived or published by later actions within the same job.
1. In your GitHub repository, create the `.github/workflows/` directory to store your workflow files.
2. In the `.github/workflows/` directory, create a new file called `dita-ot-build-actions.yml` and add the following code. name: CI 'on': push: branches: - master jobs: build-dita: name: Build DITA runs-on: ubuntu-latest steps: - name: Git checkout uses: actions/checkout@v2 This setup ensures the action runs whenever code is updated on the `master` branch and checks out the codebase.
3. In the same file, add the following code. - name: Build PDF uses: dita-ot/dita-ot-action@master with: input: document.ditamap transtype: pdf output-path: out This action specifies the following: `name` defines the name of the action to be displayed within the GitHub repository `uses` specifies the name and version of the GitHub Action to run. Use `dita-ot/dita-ot-action@master` to run the latest version. `input` specifies the name and location of the input map file within the GitHub repository (relative to the repository root) `transtype` sets the output format to PDF, and `output-path` writes the output to the `out` folder within the running action
The `docsrc/samples` folder in the DITA-OT installation directory contains several complete examples. The following GitHub Action generates styled HTML and PDF outputs.
![Sample GitHub Action: dita-ot-dir/docsrc/samples/github-actions/dita-ot-pipeline.yaml](d10729e13108)
The Build HTML5 + Bootstrap step reuses the `input`, `transtype` and `output-path` settings. In addition, additional DITA-OT plug-ins can be loaded using the `plugins` parameter, with each plug-in separated by a comma or new line separator.
The Build PDF step uses an alternative syntax where the `install` and `build` parameters are used to run arbitrary commands from the command line.
### Building output using Ant
*You can use Ant to run DITA Open Toolkit and generate output. You can use the complete set of parameters that the toolkit supports.*
> **[NOTE]** DITA-OT still supports Ant builds, but the `dita` command offers a simpler command interface, sets all required environment variables, and allows you to run DITA-OT without setting up anything beforehand.
#### Apache Ant
*Apache Ant is a Java-based, open-source build tool provided by the Apache Foundation. It can be used to declare a sequence of build actions. It is well suited for both development and document builds. The toolkit ships with a copy of Ant.*
DITA-OT uses Ant to manage the XSLT scripts that are used to perform the various transformation; it also uses Ant to manage intermediate steps that are written in Java.
The most important Ant script is the `build.xml` file. This script defines and combines common pre-processing and output transformation routines; it also defines the DITA-OT extension points.
#### Building output using Ant
*You can build output with an Ant build script that provides the DITA-OT parameters.*
1. Open a command prompt or terminal session.
2. Issue the following command: Linux or macOS  `bin/ant` -f `build-script target` Windows `bin\ant` -f `build-script target` where: `build-script` is name of the Ant build script. `target` is an optional switch that specifies the name of the Ant target that you want to run. If you do not specify a target, the value of the default attribute for the Ant project is used.
#### Creating an Ant build script
*Instead of typing the DITA-OT parameters at the command prompt, you might want to create an Ant build script that contains all of the parameters.*
1. Create an XML file that contains the following content: <?xml version="1.0" encoding="UTF-8" ?> <project name="%project-name%" default="%default-target%" basedir="."> <property name="dita.dir" location="%path-to-DITA-OT%"/> <target name="%target-name%"> <ant antfile="${dita.dir}/build.xml"> <property name="args.input" value="%DITA-input%"/> <property name="transtype" value="html5"/> </ant> </target> </project> You will replace the placeholder content (indicated by the % signs) with content applicable to your environment.
2. Specify project information:
  1. Set the value of the name attribute to the name of your project.
  2. Set the value of the default attribute to the name of a target in the build script. If the build script is invoked without specifying a target, this target will be run.
3. Set the value of the `dita.dir` property to the location of the DITA-OT installation. This can be a fully qualified path, or you can specify it relative to the location of the Ant build script that you are writing.
4. Create the Ant target:
  1. Set the value of the name attribute.
  2. Specify the value for the `args.input` property.
  3. Specify the value of the `transtype` property.
5. Save the build script.
The following Ant build script generates CHM and PDF output for two sample DITA maps.
<?xml version="1.0" encoding="UTF-8"?> <project name="build-chm-pdf" default="all" basedir="."> <property name="dita.dir" location="${basedir}/../../.."/> <target name="all" description="build CHM and PDF" depends="chm,pdf"/> <target name="chm" description="build CHM"> <ant antfile="${dita.dir}/build.xml"> <property name="args.input" location="../sequence.ditamap"/> <property name="transtype" value="htmlhelp"/> <property name="output.dir" location="../out/chm"/> <property name="args.gen.task.lbl" value="YES"/> </ant> </target> <target name="pdf" description="build PDF"> <ant antfile="${dita.dir}/build.xml"> <property name="args.input" location="../taskbook.ditamap"/> <property name="transtype" value="pdf"/> <property name="output.dir" location="../out/pdf"/> <property name="args.gen.task.lbl" value="YES"/> <property name="args.rellinks" value="nofamily"/> </ant> </target> </project>
In addition to the mandatory parameters (`args.input` and `transtype`), the `chm` and `pdf` targets each specify some optional parameters: The `args.gen.task.lbl` property is set to `YES`, which ensures that headings are automatically generated for the sections of task topics. The `output.dir` property specifies where DITA-OT writes the output of the transformations.
The `pdf` target also specifies that related links should be generated in the PDF, but only those links that are created by relationship tables and link elements.
Finally, the `all` target specifies that both the `chm` and `pdf` target should be run.
### Using the Java API
*DITA Open Toolkit includes a Java Application Programming Interface to allow developers to embed the toolkit more easily into other Java programs.*
When using the API, programmers don’t need to know or care that DITA-OT uses Ant, they can just use Java.
> **[NOTE]** When running DITA-OT via the `dita` command, an `ant` shell script handles the classpath setup, but when using the API the classpath should be set up as part of the normal classpath configuration for the Java application.
#### Example usage
```java normalize-space show-line-numbers show-whitespace
// Create a reusable processor factory with DITA-OT base directory
ProcessorFactory pf = ProcessorFactory.newInstance(ditaDir);
// and set the temporary directory
pf.setBaseTempDir(tempDir);
// Create a processor using the factory and configure the processor
Processor p = pf.newProcessor("html5")
.setInput(mapFile)
.setOutputDir(outDir)
.setProperty("nav-toc", "partial");
// Run conversion
p.run();
```
By default, running DITA-OT via the API will write a debug log to the temporary directory. A custom SLF4J logger can also be used to access the log via the Simple Logging Facade for Java.
The processor cleans the temporary directory by default, but this can be disabled to simplify debugging in cases where the processor failed.
> **[TIP]** See the DITA-OT Java API documentation in the `doc/api/` folder of the DITA-OT distribution package for information on the packages, classes, interfaces and methods provided by the Java API.
#### Downloading DITA-OT from Maven Central
As of version 2.5, the DITA Open Toolkit base library (`dost.jar`) is available via the Maven 2 Central Repository. You can use this mechanism to download the main JAR file and include it in the build for other Java projects.
To locate the latest version, search for the `org.dita-ot` group ID.
> **[IMPORTANT]** The `dost.jar` file provides only the DITA Open Toolkit base library. It does **not** contain the full DITA-OT distribution and cannot be used to run DITA-OT by itself. You will need to ensure that your build installs the other files and directories required for the toolkit along with the dependencies for your project.
## Extending DITA-OT with plug-ins
*You can extend DITA Open Toolkit with plug-ins that change the default transformations, add new output formats, or implement DITA specializations. A variety of open source plug-ins are available from the plug-in registry at dita-ot.org/plugins.*
### Installing plug-ins
*Use the `dita install` subcommand to install plug-ins.*
1. At the command-line prompt, enter the following command: `dita install` `<plug-in>` where: the optional `<plug-in>` argument is one of the following: the unique `ID` of the plug-in as defined in the plug-in registry at dita-ot.org/plugins (or a local registry) the remote `URL` of the plug-in’s distribution ZIP file the name of a local ZIP `file` [TIP] If no `ID`, `URL`, or `file` argument is provided, the installation process reloads the current set of plug-ins from the `plugins` directory (or any custom locations defined via the `pluginsdir` property in the `configuration.properties` file in the `config` directory). This approach can be used to add or remove multiple plug-ins at once, or any individual plug-ins you have already copied to (or removed from) the plug-in directories. Any plug-ins added or removed in the process will be listed by their plug-in ID.
### Removing plug-ins
*Use the `dita uninstall` subcommand to remove a plug-in.*
1. At the command-line prompt, enter the following command: `dita uninstall` `<plug-in-id>` where: `<plug-in-id>` is the unique ID of the plug-in, as defined in the plug-in’s configuration file (`plugin.xml`). [ATTENTION] The `uninstall` subcommand also removes the corresponding plug-in directory from the `plugins` folder.
### Adding plug-ins via the registry
*DITA-OT supports a plug-in registry that makes it easier to discover and install new plug-ins. The registry provides a searchable list of plug-ins at dita-ot.org/plugins.*
In the past, installing plug-ins required you to either download a plug-in to your computer and provide the path to the plug-in archive (.zip file) or pass the URL of the plug-in distribution file to the `dita` command and let DITA-OT download the file. This required that you know the URL of the plug-in distribution package.
#### Installing plug-ins from the registry
With the registry, you can now search the list of available plug-ins at dita-ot.org/plugins and install new plug-ins by name and optional version.
Search the registry for a plug-in and install it by providing the plug-in name to the `dita` command.
```syntax-bash
dita --install=<plugin-name>
```
If the registry includes multiple versions of the same plug-in, you can specify the version to install as follows:
```syntax-bash
dita --install=<plugin-name>@<plugin-version>
```
If the plug-in requires other plug-ins, those are also installed recursively.
For example, to revert PDF output to the legacy PDF2 layout that was the default in DITA-OT before 2.5, install the `org.dita.pdf2.legacy` plug-in as follows:
```syntax-bash
dita --install=org.dita.pdf2.legacy
```
If a matching plug-in cannot be found, an error message will appear. Possible reasons for failure include:
- A plug-in with the specified name was not found in the registry
- A plug-in with the specified version was not found in the registry
- The specified plug-in version is not compatible with the installed DITA-OT version
- None of the available plug-in versions are compatible with the installed DITA-OT version
#### Publishing plug-ins to the registry
The contents of the DITA Open Toolkit plug-in registry are stored in a Git repository at github.com/dita-ot/registry. New plug-ins or new versions can be added by sending a pull request that includes a single new plug-in entry in JavaScript Object Notation (JSON) format.
> **[NOTE]** As for all other contributions to the project, pull requests to the registry must be signed off by passing the `--signoff` option to the `git commit` command to certify that you have the rights to submit this contribution. For more information on this process, see signing your work.
The version entries for each plug-in are stored in a file that is named after the plug-in ID as `<plugin-name>.json`. The file contains an array of entries with a pre-defined structure. You should have one entry for each supported version of the plug-in.
**Plug-in version entry structure**
|Key|Mandatory|Description|
|-|-|-|
|`name`|yes|Plug-in name|
|`vers`|yes|Plug-in version in semantic versioning format|
|`deps`|yes|Array of dependency entries. The only mandatory plug-in dependency is `org.dita.base`, which defines the supported DITA-OT platform.|
|`url`|yes|Absolute URL to plug-in distribution file|
|`cksum`|no|SHA-256 hash of the plug-in distribution file|
|`description`|no|Description of the plug-in|
|`keywords`|no|Array of keywords|
|`homepage`|no|Plug-in homepage URL|
|`license`|no|License in SPDX format|
> **[TIP]** To calculate the SHA-256 checksum for the `cksum` key, use `shasum -a 256 <plugin-file>` on macOS or Linux. With Windows PowerShell, use `Get-FileHash <plugin-file> | Format-List`.
**Structure for dependency entries**
|Key|Mandatory|Description|
|-|-|-|
|`name`|yes|Plug-in name|
|`req`|yes|Required plug-in version in semantic versioning format that may contain ranges.|
> **[NOTE]** Version numbers in the `vers` and `req` keys use the three-digit format specified by semantic versioning. An initial development release of a plug-in might start at version 0.1.0, and an initial production release at 1.0.0. If your plug-in requires DITA-OT 3.1 or later, set the `req` key to `>=3.1.0`. Using the greater-than sign allows your plug-in to work with compatible maintenance releases, such as 3.1.3. If the requirement is set to `=3.1.0`, the registry will only offer it for installation on that exact version.
#### Sample plug-in entry file
The example below shows an entry for the `DocBook` plug-in. The complete file is available in the registry as org.dita.docbook.json.
```json
[
  {
    "name": "org.dita.docbook",
    "description": "Convert DITA to DocBook.",
    "keywords": ["DocBook"],
    "homepage": "https://github.com/dita-ot/org.dita.docbook/",
    "vers": "2.3.0",
    "license": "Apache-2.0",
    "deps": [
      {
        "name": "org.dita.base",
        "req": ">=2.3.0"
      }
    ],
    "url": "https://github.com/dita-ot/org.dita.docbook/archive/2.3.zip",
    "cksum": "eaf06b0dca8d942bd4152615e39ee8cfb73a624b96d70e10ab269ed6f8a13e21"
  }
]
```
#### Maintaining multiple plug-in versions
When you have multiple versions of a plug-in, include an entry for each version, separated by a comma:
```json
[
  {
    "name": "org.example.myplugin",
     [...]
    "vers": "1.0.1",
     [...]
  },
  {
    "name": "org.example.myplugin",
     [...]
    "vers": "2.1.0",
     [...]
  }
]
```
> **[TIP]** To publish a new version of your plug-in to the registry, add a new entry to the array in the existing plug-in entry file rather than overwriting an existing entry. This allows users to install the previous version of the plug-in if they are using an older version of DITA-OT.
#### Adding custom registries
In addition to the main plug-in registry at dita-ot.org/plugins, you can create a registry of your own to store the custom plug-ins for your company or organization.
A registry is just a directory that contains JSON files like the one above; each JSON file represents one entry in the registry. To add a custom registry location, edit the `config/configuration.properties` file in the DITA-OT installation directory and add the URL for your custom registry directory to the `registry` key value, separating each entry with a space.
> **[TIP]** Custom registry entries are a simple way to test your own plug-in entry file before submitting to a common registry.
#### Testing with a custom registry
To test your plug-in entry with a custom registry:
1. Fork the plug-in registry, which creates a new repository under your GitHub username — for example, `https://github.com/USERNAME/registry.git`.
2. Create a new branch for your plug-in entry, and add the JSON file to the branch — for example, create `org.example.newPlugin.json` in the branch `addPlugin`.
3. As long as your repository is accessible, that branch now represents a working “custom registry” that can be added to the `config/configuration.properties` file. Edit the `registry` key and add the raw GitHub URL for the branch that contains the JSON file. With the example username and branch name above, you can add your registry with:registry=https://raw.githubusercontent.com/USERNAME/registry/addPlugin/ http://plugins.dita-ot.org/
4. You can now test the plug-in installation with: `dita` `--install`=org.example.newPlugin
5. Once you’ve confirmed that the entry works, you can submit a pull request to have your entry added to the common registry.
### Creating custom plug-ins
*In addition to adding plug-ins from the plug-in registry at dita-ot.org/plugins, you can create custom DITA-OT plug-ins of your own to modify the default output, add new output formats, support new languages, or implement DITA topic specializations.*
A plug-in consists of a directory, typically stored within the `plugins/` subdirectory of the DITA-OT installation. Every plug-in is controlled by a file named `plugin.xml`, which is located in the root directory of the plug-in.
#### Plug-in benefits
*Plug-ins allow you to extend the toolkit in a way that is consistent, easy-to-share, and possible to preserve through toolkit upgrades.*
The DITA-OT plug-in mechanism provides the following benefits:
- Plug-ins can easily be shared with other users, teams, or companies. Typically, all users need to do is to unzip and run a single installation command. With many builds, even that installation step is automatic.
- Plug-ins permit overrides or customizations to grow from simple to complex over time, with no increased complexity to the extension mechanism.
- Plug-ins can be moved from version to version of DITA-OT by reinstalling or copying the directory from one installation to another. There is no need to re-integrate code based on updates to DITA-OT core processing.
- Plug-ins can build upon each other. If you like a plug-in, simply install that plug-in, and then create your own plug-in that builds on top of it. The two plug-ins can then be distributed to your team as a unit, or you can share your own extensions with the original provider.
#### Plug-in descriptor file
*The plug-in descriptor file (`plugin.xml`) controls all aspects of a plug-in, making each extension visible to the rest of the toolkit. The file uses pre-defined extension points to locate changes, and then integrates those changes into the core DITA-OT code.*
##### Validating plug-ins
DITA-OT includes a RELAX NG schema file that can be used to validate the `plugin.xml` files that define the capabilities of each plug-in.
To ensure the syntax of your custom plug-in is correct, include an xml-model processing instruction at the beginning of the `plugin.xml` file, immediately after the XML prolog:
xml-model href="https://www.dita-ot.org/rng/plugin.rnc" type="application/relax-ng-compact-syntax"
If your authoring environment does not apply this schema automatically, point your editor to `dita-ot-dir/resources/plugin.rnc` to associate the schema with your plug-in file.
##### Plug-in identifiers
Every DITA-OT plug-in must have a unique identifier composed of one or more dot-delimited tokens, for example, `com.example.rss`. This identifier is used to identify the plug-in to the toolkit for installation, processing, and when determining plug-in dependencies.
> **[NOTE]** The default DITA-OT plug-ins use a reverse domain naming convention, as in `org.dita.html5`; this is strongly recommended to avoid plug-in naming conflicts.
Each token can include only the following characters: Lower-case letters (a-z) Upper-case letters (A-Z) Numerals (0-9) Underscores (_) Hyphens (-)
##### plugin
The root element of the `plugin.xml` file is plugin, which has a required id attribute set to the unique plug-in identifier.
![Sample plugin element](d10729e15199)
##### Plug-in elements
The plugin element can contain the following child elements:
- **extension-point**: An optional element that defines a new extension point that can be used by other DITA-OT plug-ins. The following attributes are supported: Attribute Description Required? id Extension point identifier Yes name Extension point description No Like plug-in identifiers, extension point identifiers are composed of one or more dot-delimited tokens. [NOTE] Extension point identifiers should begin with the identifier of the defining plug-in and append one or more tokens, for example, `org.dita.example.pre`. Sample extension-point element <extension-point id="dita.xsl.html5" name="HTML5 XSLT import"/>
- **feature**: An optional element that supplies values to a DITA-OT extension point. The following attributes are supported: Attribute Description Required? extension Identifier of the DITA-OT extension point Yes value Comma separated string value of the extension Either the value or file attribute must be specified file Name and path of a file containing data for the extension point. Depending on the extension point, this might be specified as an absolute path, a path relative to the `plugin.xml` file, or a path relative to the DITA-OT root. Either the value or file attribute must be specified desc Feature description No type Type of the value attribute No Sample feature elements If more than one feature element supplies values to the same extension point, the values are additive. For example, the following are equivalent: <feature extension="org.dita.example.extension-point" value="a,b,c"/> <feature extension="org.dita.example.extension-point" value="a"/> <feature extension="org.dita.example.extension-point" value="b"/> <feature extension="org.dita.example.extension-point" value="c"/>
- **metadata**: An optional element that defines metadata. The following attributes are supported: Attribute Description Required? type Metadata name Yes value Metadata value Yes Sample metadata element <metadata type="foo" value="bar"/>
- **require**: An optional element that defines plug-in dependencies. The following attributes are supported: Attribute Description Required? plugin The identifier of the required plug-in. To specify alternative requirements, separate plug-in identifiers with a vertical bar. Yes importance Identifies whether the plug-in is `required` (default) or `optional`. DITA-OT provides a warning if a required plug-in is not available. No Sample require element <require plugin="org.dita.html5"/>
- **template**: An optional element that defines files that should be treated as templates. Template files can be used to integrate DITA-OT extensions. Templates typically extend the default transformation-type-specific build files via dita:extension elements. When the plug-in installation process runs, template files are used to recreate build files, and the specified extension points are replaced with references to the appropriate plug-ins. The following attributes are supported: Attribute Description Required? file Name and path to the template file, relative to the `plugin.xml` file Yes Sample template element <template file="build_dita2html5_template.xml"/>
- **transtype**: An optional element that defines a new output format (transformation type). The following attributes are supported: Attribute Description Required? name Transformation name Yes desc Transformation type description No abstract When true, sets the transformation type as abstract, meaning it can be extended by other plug-ins, but cannot be used directly. For example, the `org.dita.base` plug-in defines an abstract base transformation type that is extended by other DITA-OT plug-ins. No extends Specifies the name of the transformation type being extended No Sample transtype element <transtype name="base" abstract="true" desc="Common"> [...] <param name="link-crawl" desc="Specifies whether to crawl only topic links found in maps, or all discovered topic links." type="enum"> <val>map</val> <val default="true">topic</val> </param> [...] </transtype> The transtype element may define additional parameters for the transformation type using the following child elements. param An optional element that specifies a parameter for the transformation type. The following parameter attributes are supported: Attribute Description Required? name Parameter name Yes desc Parameter description No type Parameter type (enum, file, string) Yes deprecated When true, identifies this parameter as deprecated No required When true, identifies this parameter as required No val A child of param (when type=enum) that specifies an enumeration value. The following attributes are supported: Attribute Description Required? default When true, sets the enumeration value as the default value of the parent param Only for the default val
Any extension that is not recognized by DITA-OT is ignored. Since DITA-OT version 1.5.3, you can combine multiple extension definitions within a single `plugin.xml` file; in older versions, only the last extension definition was used.
##### Example plugin.xml file
The following is a sample of a `plugin.xml` file. This file adds support for a new set of specialized DTDs, and includes an override for the XHTML output processor.
This `plugin.xml` file would go into a directory such as `DITA-OT/plugins/music/` and referenced supporting files would also exist in that directory. A more extensive sample using these values is available in the actual music plug-in, available on SourceForge.
```xml normalize-space show-line-numbers show-whitespace
<plugin id="org.metadita.specialization.music">
  <feature extension="dita.specialization.catalog.relative"
           file="catalog-dita.xml"/>
  <feature extension="dita.xsl.xhtml" file="xsl/music2xhtml.xsl"/>
</plugin>
```
#### Plug-in coding conventions
*To ensure custom plug-ins work well with the core toolkit code and remain compatible with future releases, the DITA Open Toolkit project recommends that plug-ins use modern development practices and common coding patterns.*
##### Best practices
Adhering to certain development practices will properly isolate your code from that of DITA Open Toolkit. This will make it easier to you to upgrade to new versions of DITA-OT when they are released.
- Use a properly-constructed DITA-OT plug-in.
- Use a version control system to store your code.
- Store the source code of your plug-ins outside of the DITA-OT installation directory, and add the repository location to the list of plug-in directories defined in the `plugindirs` entry of the `configuration.properties` file.
- Never modify any of the core DITA-OT code. [TIP] You may want to set the permissions on default plug-in directories such as `org.dita.pdf2` to “read-only” to ensure that you do not accidentally modify the files within as you develop your customized plug-in.
- Avoid copying entire DITA-OT files into your customization plug-in. When you only copy the attribute sets and templates that you need to override, there is less risk of impact from new features or fixes in the base code, making your code more stable and easier to upgrade between releases.
- If you only need to change a few attribute sets and templates, you may prefer to store your overrides in `custom.xsl` files, or a simple folder hierarchy within your custom plug-in.
- In cases that require substantial customizations, you may prefer to organize the files in a folder structure that mimics the hierarchy of the default plug-in you are customizing. This facilitates comparisons with the default settings in the base plug-in and makes it easier to migrate your changes to new toolkit versions. See PDF plug-in structure for information on the files in the base PDF plug-in.
- Upgrade your customization plug-in to new versions of DITA-OT regularly. Do not wait through several major releases before upgrading.
##### Use a custom namespace
For XSLT customizations, use a custom namespace for any modified template modes, template names, attribute sets, functions, and variables. This helps to clarify which portions of the code are specific to your customizations, and serves to isolate your changes in the event that items with the same name are added to the base plug-ins in the future.
For example, instead of creating a template named `searchbar`, use something like `corp:searchbar` instead. This ensures that if future versions of DITA-OT add a `searchbar` template, your custom version will be unaffected.
Instead of: <xsl:template name="searchbar"/>
use: <xsl:template name="corp:searchbar"/>
##### Upgrade stylesheets to XSLT 2.0
The Saxon project has announced plans to remove XSLT 1.0 support from the Saxon-HE library that ships with DITA-OT:
DITA-OT 3.0 and 3.0.1 included Saxon-HE 9.8.0.5, which rejects XSLT stylesheets that specify `version="1.0"`. Plug-ins with XSLT templates specifying version 1.0 will fail with the message “XSLT 1.0 compatibility mode is not available in this configuration.”
To resolve this issue, change any occurrences of `<xsl:stylesheet version="1.0">` in custom plug-in stylesheets to at least `<xsl:stylesheet version="2.0">`.
> **[TIP]** DITA-OT 3.0.2 includes Saxon-HE 9.8.0.7, which restores XSLT 1.0 backwards-compatibility mode, but the DITA Open Toolkit project recommends upgrading all stylesheets to XSLT 2.0 to ensure plug-ins remain compatible with future versions of DITA-OT and Saxon-HE.
##### Use custom pipeline elements
In Ant scripts, use the XSLT module from DITA-OT instead of Ant’s built-in xslt or style tasks.
The XSLT module allows access to DITA-OT features like using the job configuration to select files in the temporary folder based on file metadata and custom XSLT extension functions.
> **[IMPORTANT]** Future versions of DITA-OT may switch to a new XML resolver or in-memory storage features that are not supported by Ant’s XSLT task. To ensure compatibility with future releases, plug-ins should replace these constructs with custom pipeline elements.
Instead of:
<xslt style="${dita.plugin.example.dir}/custom.xsl" basedir="${dita.temp.dir}" destdir="${dita.output.dir}" includesfile="${dita.temp.dir}/${fullditatopicfile}"/>
use:
<pipeline> <xslt style="${dita.plugin.example.dir}/custom.xsl" destdir="${dita.output.dir}"> <ditafileset format="dita" /> </xslt> </pipeline>
##### Use the plug-in directory property
In Ant scripts, always refer to files in other plug-ins using the `dita.plugin.plugin-id.dir` property.
Instead of:
<property name="base" location="../example/custom.xsl"/>
use:
<property name="base" location="${dita.plugin.example.dir}/custom.xsl"/>
This fixes cases where plug-ins are installed to custom plug-in directories or the plug-in folder name doesn’t match the plug-in ID.
> **[TIP]** For details, see Referencing files from other plug-ins.
##### Use the plugin URI scheme
In XSLT, use the `plugin` URI scheme in xsl:import and xsl:include to reference files in other plug-ins.
Instead of:
<xsl:import href="../../org.dita.base/xsl/common/output-message.xsl"/>
use:
<xsl:import href="plugin:org.dita.base:xsl/common/output-message.xsl"/>
As with the plug-in directory property in Ant, this allows plug-ins to resolve to the correct directory even when a plug-in moves to a new location. The plug-in is referenced using the syntax `plugin:plugin-id:path/within/plugin/file.xsl`.
> **[TIP]** For details, see Referencing files from other plug-ins.
##### Use ditafileset to select files
In Ant scripts, use ditafileset to select resources in the temporary directory.
For example, to select all images referenced by input DITA files, instead of:
<copy todir="${copy-image.todir}"> <fileset dir="${user.input.dir}"> <includes name="*.jpg"/> <includes name="*.jpeg"/> <includes name="*.png"/> <includes name="*.gif"/> <includes name="*.svg"/> </fileset> </copy>
use:
<copy todir="${copy-image.todir}"> <ditafileset format="image" /> </copy>
The ditafileset resource collection can be used to select different types of files.
**Usage examples of ditafileset**
|Example|Description|
|-|-|
|`<ditafileset format="dita"/>`|Selects all DITA topics in the temporary directory.|
|`<ditafileset format="ditamap"/>`|Selects all DITA maps in the temporary directory.|
|`<ditafileset format="image"/>`|Selects images of all known types in the temporary directory.|
##### Match elements with their class attribute
Use class attributes to match elements in XPATH expressions instead of element names.
For example, instead of: <xsl:template match="p"/>
use: <xsl:template match="*[contains(@class,' topic/p ')]"/>
Specialization-aware processing uses these classes to distinguish the general class of elements to which the current element belongs.
> **[TIP]** Matching classes instead of elements ensures that the expression also applies to any specialized elements as well as to their more general ancestors. This means you can define new markup without necessarily requiring new processing rules.
##### Validating plug-ins
DITA-OT includes a RELAX NG schema file that can be used to validate the `plugin.xml` files that define the capabilities of each plug-in.
To ensure the syntax of your custom plug-in is correct, include an xml-model processing instruction at the beginning of the `plugin.xml` file, immediately after the XML prolog:
xml-model href="https://www.dita-ot.org/rng/plugin.rnc" type="application/relax-ng-compact-syntax"
If your authoring environment does not apply this schema automatically, point your editor to `dita-ot-dir/resources/plugin.rnc` to associate the schema with your plug-in file.
#### Plug-in dependencies
*A DITA-OT plug-in can be dependent on other plug-ins. Prerequisite plug-ins are installed first, which ensures that DITA-OT handles XSLT overrides correctly.*
The require element in the `plugin.xml` file specifies whether the plug-in has dependencies. Use require elements to specify prerequisite plug-ins, in order from most general to most specific.
If a prerequisite plug-in is missing, DITA-OT prints a warning during installation. To suppress the warning but keep the installation order if both plug-ins are present, add `importance="optional"` to the require element.
If a plug-in can depend on any one of several optional plug-ins, separate the plug-in IDs with a vertical bar. This is most useful when combined with `importance="optional"`.
##### Example: Plug-in with a prerequisite plug-in
The following plug-in will only be installed if the plug-in with the ID `com.example.primary` is available. If that plug-in is not available, a warning is generated and the installation operation fails.
```xml normalize-space show-line-numbers show-whitespace
<plugin id="com.example.builds-on-primary">
  <!-- ... Extensions here -->
  <require plugin="com.example.primary"/>
</plugin>
```
##### Example: Plug-in that has optional plug-ins
The following plug-in will only be installed if either the plug-in with the ID `pluginA` or the plug-in with the ID `pluginB` is available. If neither of those plug-ins are installed, a warning is generated but the installation operation is completed.
```xml normalize-space show-line-numbers show-whitespace
<plugin id="pluginC">
  <!-- ...extensions here -->
  <require plugin="pluginA|pluginB" importance="optional"/>
</plugin>
```
##### Referencing files from other plug-ins
*Starting with DITA-OT 1.5.4, you can use the `plugin:plugin-id` URI extension and the `${dita.plugin.plugin-id.dir}` Ant variable to reference the base path of another installed DITA-OT plug-in.*
Sometimes you need to reference content in another DITA-OT plug-in. However, the path to an installed plug-in is not guaranteed to be the same between different installed instances of DITA-OT. The `plugin:plugin-id` URI extension and `${dita.plugin.plugin-id.dir}` Ant variable are provided so your build and XSLT files always use the correct path to the plug-in.
Within a single plug-in, you can safely use relative path references, for example, `xsl/my.xsl` without specifying the path to the plug-in itself.
- Use `${dita.plugin.plugin-id.dir}` in Ant build files. Use the Ant variable `${dita.plugin.plugin-id.dir}` anywhere in your build file or template to point to the base path of an installed DITA-OT plug-in. The following example copies CSS files from the HTML5 plug-in: <copy todir="${dita.temp.dir}/css"> <fileset dir="${dita.plugin.org.dita.html5.dir}/css" includes="*.css"/> </copy>
- Use `plugin:plugin-id` in XSLT files. Use the URI extension `plugin:plugin-id` at the beginning of a file reference—usually in xsl:import—to point to the base path of an installed DITA-OT plug-in. The following example imports the base output-message.xsl processing: <xsl:import href="plugin:org.dita.base:xsl/common/output-message.xsl"/> To use the URI extension, your plug-in must reference the DITA-OT catalog file. In your Ant build file, add an xmlcatalog element referencing the DITA-OT catalog file as a child of the xslt element. <xslt style="xsl/my.xsl" in="${dita.temp.dir}/input.file" out="${dita.temp.dir}/output.file"> <xmlcatalog refid="dita.catalog"/> </xslt>
For both of these methods, make sure you use the plug-in ID (defined in the `plugin.xml` file) rather than the folder name of the plug-in. In many cases, the folder name is not the same as the plug-in ID.
#### Plug-in use cases
*Plug-ins allow you to extend the functionality of DITA-OT. This might entail adding support for specialized document types, integrating processing overrides, or defining new output transformations.*
##### Setting parameters with plug-ins
*To ensure that output is always generated with the same settings, you can create a plug-in to define a new output format that automatically sets certain DITA-OT parameters.*
You might want to build a transformation type that ensures that certain DITA-OT parameters are used. For example, consider the following scenario.
###### Draft PDFs
You want to ensure that PDFs generated for internal review have the following characteristics:
- Use company style sheets
- Make draft comments visible to the reviewers, as they contain queries from the information developers
- Print the file names of the graphics underneath figures, so that graphic artists can more quickly respond to requested changes
To accomplish this, you can create a new plug-in. In the Ant script that defines the transformation type, specify the DITA-OT parameters. For example, to render draft comments and art labels, add property elements to specify the DITA-OT parameters:
<?xml version='1.0' encoding='UTF-8'?> <project name="com.example.draft.pdf"> <target name="dita2draft.pdf.init"> <property name="customization.dir" location="${dita.plugin.com.example.draft.pdf.dir}/cfg"/> **<property name="args.draft" value="yes"/>** **<property name="args.artlbl" value="yes"/>** </target> <target name="dita2draft.pdf" depends="dita2draft.pdf.init, dita2production.pdf, dita2pdf2"/> </project>
##### Adding a new target to the Ant build process
*As of DITA-OT 3.0, the `ant.import` extension point can be used to make new targets available to the Ant processing pipeline. This can be done as part of creating a new transformation, extending pre-processing, or simply to make new Ant targets available to other plug-ins.*
1. Create an Ant project file that contains the new target(s).
2. Create the `plugin.xml` file: <plugin id="`plugin-id`"> <feature extension="ant.import" file="`build-file`"/> </plugin>where: `plugin-id` is the plug-in identifier, for example, `com.example.ant`. `build-file` is the Ant project file that contains the new build target(s).
3. Use the `dita install` subcommand to install the plug-in. [NOTE] For more information, see Installing plug-ins.
The targets from the project (`build-file`) are copied into the `build.xml` file, using the correct path. This makes the new Ant targets available to other processes.
> **[TIP]** Earlier versions of DITA-OT use the `dita.conductor.target.relative` to call a wrapper file with a dummy task that imports the Ant project file. This approach is still supported for backwards compatibility, but the simpler `ant.import` approach described above should be used for all new customizations.
##### Adding an Ant target to the pre-processing pipeline
*You can add an Ant target to the pre-processing pipeline. This enables you to insert additional processing before or after the pre-processing chain or a specific step in the pre-processing operation.*
You can use the `depend.preprocess.pre` and `depend.preprocess.post` extension points to run a target before or after the entire pre-processing operation. In addition, there are extension points that enable you to run an Ant target before specific pre-processing steps.
> **[TIP]** For maximum compatibility with future versions of DITA-OT, most plug-ins should use the extension points that run **before** or **after** pre-processing.
1. Define and integrate the new Ant target.
2. Create the following `plugin.xml` file: <plugin id="`plugin-id`"> <feature extension="`extension-point`" value="`Ant-target`"/> </plugin>where `plugin-id` is the plug-in identifier. `extension-point` is a pre-processing extension point. `Ant-target` is the name of the Ant target.
3. Use the `dita install` subcommand to install the plug-in. [NOTE] For more information, see Installing plug-ins.
###### Example
The following `plugin.xml` file specifies that the `myAntTargetBeforeChunk` target is always run before the `chunk` step in the pre-processing stage.
```xml normalize-space show-line-numbers show-whitespace
<plugin id="com.example.extendchunk">
  <feature extension="depend.preprocess.chunk.pre"
           value="myAntTargetBeforeChunk"/>
</plugin>
```
It assumes that the `myAntTargetBeforeChunk` target has already been defined and integrated.
> **[CAUTION]** The internal order of pre-processing steps is subject to change between versions of DITA-OT. New versions may remove, reorder, combine, or add steps to the process, so the extension points **within** the pre-processing stage should only be used if absolutely necessary.
##### Adding a new transformation type
*Plug-ins can add an entirely new transformation type. The new transformation type can be very simple, such as an HTML build that creates an additional control file; it also can be very complex, adding any number of new processing steps.*
You can use the transtype element to define a new transformation type with any new custom parameters that are supported.
When a transformation type is defined, the build expects Ant code to be integrated to define the transformation process. The Ant code must define a target based on the name of the transformation type; if the transformation type is "new-transform", the Ant code must define a target named `dita2new-transform`.
1. Create an Ant project file for the new transformation. This project file must define a target named "dita2`new-transtype`," where `new-transtype` is the name of the new transformation type.
2. Create a `plugin.xml` with the following content: <plugin id="`plugin-id`"> <transtype name="`new-transtype`"/> **<feature extension="dita.transtype.print" value="`new-transtype`"/>** <feature extension="ant.import" file="`ant-file`"/> </plugin> where: `plugin-id` is the plug-in identifier, for example, com.dita-ot.pdf. `new-transtype` is the name of the new transformation, for example, dita-ot-pdf. `ant-file` is the name of the Ant file, for example, `build-dita-ot-pdf.xml`. Exclude the content that is highlighted in bold if the transformation is not intended for print.
3. Use the `dita install` subcommand to install the plug-in. [NOTE] For more information, see Installing plug-ins.
###### Examples
![Creating a new print transformation](d10729e17752)
![Defining new parameters](d10729e17786)
##### Processing topics with XSLT in preprocess
*You can add an Ant target to the end of the pre-processing pipeline that transforms all topics. This is useful if you want to modify topics before transtype-specific processing, for example to modularize the code or reuse the same processing in multiple transformation types.*
1. Create a plug-in descriptor file `plugin.xml` that imports a new Ant buildfile `build.xml` and adds an Ant target after pre-processing. <?xml version="1.0" encoding="utf-8"?> <?xml-model href="https://www.dita-ot.org/rng/plugin.rnc" type="application/relax-ng-compact-syntax"?> <plugin id="plugin-id"> <feature extension="ant.import" file="build.xml"/> <feature extension="depend.preprocess.post" value="uniform-decimals"/> </plugin>
2. Create an Ant buildfile `build.xml` with a target to process all DITA topics in the temporary directory. <?xml version="1.0" encoding="utf-8"?> <project> <target name="uniform-decimals"> <pipeline taskname="xslt"> <xslt basedir="${dita.temp.dir}" style="${dita.plugin.plugin-id.dir}/filter.xsl"> <ditafileset format="dita" processingRole="normal"/> </xslt> </pipeline> </target> </project>
3. Create an XSLT stylesheet `filter.xsl` to filter topic content. <?xml version="1.0" encoding="utf-8"?> <xsl:stylesheet version="2.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform" xmlns:xs="http://www.w3.org/2001/XMLSchema" exclude-result-prefixes="xs"> <!-- Format keywords with a decimal number with at least two decimal points --> <xsl:template match="*[contains(@class, ' topic/keyword ')]"> <xsl:copy> <xsl:apply-templates select="@*"/> <xsl:variable name="num" select="number(.)" as="xs:double"/> <xsl:choose> <xsl:when test="$num = $num and contains(., '.')"> <xsl:attribute name="orig" select="."/> <xsl:value-of select="format-number($num, '0.00#')"/> </xsl:when> <xsl:otherwise> <xsl:apply-templates select="node()"/> </xsl:otherwise> </xsl:choose> </xsl:copy> </xsl:template> <!-- Identity template --> <xsl:template match="@* | node()"> <xsl:copy> <xsl:apply-templates select="@* | node()"/> </xsl:copy> </xsl:template> </xsl:stylesheet>
4. Use the `dita install` subcommand to install the plug-in. [NOTE] For more information, see Installing plug-ins.
##### Adding parameters to existing XSLT steps
*You can pass parameters from the Ant build to existing XSLT steps in both the pre-processing pipeline and certain DITA-OT transformations. This can be useful if you want to make the parameters available as global xsl:param values within XSLT overrides.*
1. Create an XML file that contains one or more Ant param elements nested within a dummy wrapper element. <dummy xmlns:if="ant:if" xmlns:unless="ant:unless"> *<!-- Any Ant code allowed in xslt task is possible. Example: -->* <param name="paramNameinXSLT" expression="${antProperty}" if:set="antProperty"/> </dummy>
2. Construct a `plugin.xml` file that contains the following content: <plugin id="`plugin-id`"> <feature extension="`extension-point`" file="`file`"/> </plugin>where: `plugin-id` is the plug-in identifier, for example, `com.example.newparam`. `extension-point` is the DITA-OT extension point, for example,`dita.conductor.xhtml.param`. This indicates the DITA-OT processing step where the parameters will be available. `file` is the name of the XML file that you created in step 1, for example, `insertParameters.xml`.
3. Use the `dita install` subcommand to install the plug-in. [NOTE] For more information, see Installing plug-ins.
###### Example
The following plug-in passes the parameters defined in the `insertParameters.xml` file as input to the XHTML process. Generally, an additional XSLT override will make use of the parameters to do something new with the generated content.
```xml normalize-space show-line-numbers show-whitespace
<plugin id="com.example.newparam">
  <feature extension="dita.conductor.xhtml.param"
           file="insertParameters.xml"/>
</plugin>
```
##### Overriding an XSLT-processing step
*You can override specific XSLT-processing steps in both the pre-processing pipeline and certain DITA-OT transformations.*
1. Develop an XSL file that contains the XSL override.
2. Construct a `plugin.xml` file that contains the following content: <?xml version="1.0" encoding="UTF-8"?> <plugin id="`plugin-id`"> <feature extension="`extension-point`" file="`relative-path`"/> </plugin>where: `plugin-id` is the plug-in identifier, for example, com.example.brandheader. `extension-point` is the DITA-OT extension point, for example,`dita.xsl.xhtml`. This indicates the DITA-OT processing step that the XSL override applies to. `relative-path` is the relative path and name of the XSLT file, for example, `xsl/header.xsl`.
3. Use the `dita install` subcommand to install the plug-in. [NOTE] For more information, see Installing plug-ins.
###### Example: Overriding XHTML header processing
The following two files represent a complete, simple style plug-in.
The `plugin.xml` file declares an XSLT file that extends XHTML processing:
```xml normalize-space show-line-numbers show-whitespace
<?xml version="1.0" encoding="UTF-8"?>
<plugin id="com.example.brandheader">
  <feature extension="dita.xsl.xhtml" file="xsl/header.xsl"/>
</plugin>
```
The `xsl/header.xsl` XSLT file referenced in `plugin.xml` overrides the default header processing to add a banner:
```xml normalize-space show-line-numbers show-whitespace
<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
                xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  <xsl:template name="gen-user-header">
    <div><img src="http://www.example.com/company_banner.jpg"
              alt="Example Company Banner"/></div>
  </xsl:template>
</xsl:stylesheet>
```
##### Adding a Java library to the classpath
*You can use the `dita.conductor.lib.import` extension point to add an additional Java library to the DITA-OT `classpath` parameter.*
As of DITA-OT 3.1, the Java class path is managed automatically, meaning you do not (and should not) use explicit references to Java class paths in your build scripts. In particular, the old `dost.class.path` property has been deprecated and should not be used. If you are migrating older plug-ins that manage their class path directly, you should remove any explicit class path configuration. If your plug-in was not already using the `dita.conductor.lib.import` extension point to integrate its JAR dependencies you must add it.
The effective DITA-OT class path is the combination of the JAR files in the main `lib/` directory and the plug-in-contributed JARs, which are listed in `config/env.sh`. The `env.sh` file is updated automatically when plug-ins are installed or removed.
1. If necessary, compile the Java code into a JAR file.
2. Create a `plugin.xml` file that contains the following code: <plugin id="`plugin-id`"> <feature extension="dita.conductor.lib.import" file="`file`"/> </plugin>where: `plugin-id` is the plug-in identifier, for example, `com.example.addjar`. `file` is the name of the JAR file, for example, `myJavaLibrary.jar`.
3. Use the `dita install` subcommand to install the plug-in. [NOTE] For more information, see Installing plug-ins.
In the following extended example, the `myJavaLibrary.jar` file performs a validation step during processing, and you want it to run immediately before the `conref`step.
To accomplish this, you will need to use several features:
- The JAR file must be added to the classpath.
- The Ant target must be added to the dependency chain for conref.
- An Ant target must be created that uses this class, and integrated into the code.
The files might look like the following:
![plugin.xml file](d10729e18583)
![calljava-antcode.xml file](d10729e18607)
##### Adding new diagnostic messages
*Use the `dita.xsl.messages` extension point to add plug-in-specific messages to the diagnostic messages that are generated by DITA-OT. These messages then can be used by any XSLT override.*
1. Create an XML file that contains the messages that you want to add. Be sure to use the following format for the XML file: <messages> *<!-- See resources/messages.xml for the details. -->* <message id="`Prefix``Number``Letter`" type="`Severity`"> <reason>Message text</reason> <response>How to resolve</response> </message> </messages>where: `Prefix` is a sequence of four capital letters.[NOTE] By convention, the toolkit messages use `DOTX` but any sequence can be used by plug-in developers. `Number` is a three-digit integer. `Letter` is one of the following upper-case letters: `I`, `W`, `E`, or `F`. It should match the `Severity` level specified for the type attribute.[NOTE] As the id attribute is used as a whole and not decomposed by recent versions of the toolkit, you could use any sequence as the message identifier. Nevertheless, to facilitate reuse of the plug-in and make it more readable by other users, we recommend following these guidelines. `Severity` specifies the gravity of the error. It must be one of the following values: `INFO` Informational messages are indicated with the letter `I` at the end of the message ID. They highlight the progress of transformation and call attention to conditions of which you should be aware. For example, draft comments are enabled and will be rendered in the output. `WARN` Warnings are issued when the toolkit encounters a problem that should be corrected. Processing will continue, but the output might not be as expected. Warnings are indicated with the letter `W` at the end of the message ID. `ERROR` Error messages are issued when the toolkit encounters a more severe problem, and the output is affected. For example, some content is missing or invalid, or the content is not rendered in the output. Errors are indicated with the letter `E` at the end of the message ID. `FATAL` Fatal errors appear when the toolkit encounters a severe condition, processing stops, and no output is generated. Fatal errors are indicated with the letter `F` at the end of the message ID. [NOTE] The `FATAL` value throws a fatal error message in XSLT and an exception in Java. [TIP] If the id attribute of your message is equal to the id of a default DITA-OT message, your message will override the default one. An override cannot change the severity of the overridden message.
2. Create a `plugin.xml` file that contains the following content: <plugin id="`plugin-id`"> <feature extension="dita.xsl.messages" file="`file`"/> </plugin> where: `plugin-id` is the plug-in identifier, for example, `com.example.newmsg`. `file` is the name of the new XML file containing the messages created in step 1, for example, `myMessages.xml`.
3. Use the `dita install` subcommand to install the plug-in. [NOTE] For more information, see Installing plug-ins.
Add the following call in XSLT modules to generate a message when a specific condition occurs:
```xml normalize-space show-line-numbers show-whitespace
<xsl:call-template name="output-message">
  <xsl:with-param name="id">prefixnumberletter</xsl:with-param>
  <xsl:with-param name="msg">Message text and parameters.</xsl:with-param>
</xsl:call-template>
```
You can also pass custom parameters to the template by using the msgparams parameter. The value of msgparams is a semicolon separated list of strings, where each token consists of a percent sign prefixed parameter index, equals sign and parameter value.
```xml normalize-space show-line-numbers show-whitespace
<xsl:call-template name="output-message">
  <xsl:with-param name="id">prefixnumberletter</xsl:with-param>
  <xsl:with-param name="msgparams">%1=MyFirstValue;%2=MySecondValue</xsl:with-param>
</xsl:call-template>
```
Use the `ctx` parameter if calling from a function.
##### Creating a new plug-in extension point
*If your plug-in needs to define its own extension points in an XML file, add the string "`_template`" to the filename before the file suffix. When the plug-in is installed, this file will be processed like the built-in DITA-OT templates.*
Template files are used to integrate most DITA-OT extensions. For example, the `dita2xhtml_template.xsl` file contains all of the default rules for converting DITA topics to XHTML, along with an extension point for plug-in extensions. When the plug-in is installed, the `dita2xhtml.xsl` is recreated, and the extension point is replaced with references to all appropriate plug-ins.
To mark a new file as a template file, use the template element.
The template extension namespace has the URI `http://dita-ot.sourceforge.net`. It is used to identify elements and attributes that have a special meaning in template processing. This documentation uses the `dita:` prefix to refer to elements in the template extension namespace. However, template files are free to use any prefix, provided that there is a namespace declaration that binds the prefix to the URI of the template extension namespace.
###### dita:extension element
The dita:extension elements are used to insert generated content during the plug-in installation process. There are two required attributes:
- The id attribute defines the extension point ID that provides the argument data.
- The behavior attribute defines which processing action is used.
Supported values for the behavior attribute:
- **`org.dita.dost.platform.CheckTranstypeAction`**: Create Ant condition elements to check if the `${transtype}` property value equals a supported transformation type value.
- **`org.dita.dost.platform.ImportAntLibAction`**: Create Ant pathelement elements for the library import extension point. The id attribute is used to define the extension point ID.
- **`org.dita.dost.platform.ImportPluginCatalogAction`**: Include plug-in metadata catalog content.
- **`org.dita.dost.platform.ImportPluginInfoAction`**: Create plug-in metadata Ant properties.
- **`org.dita.dost.platform.ImportStringsAction`**: Include plug-in string file content based on the generated text extension point. The id attribute is used to define the extension point ID.
- **`org.dita.dost.platform.ImportXSLAction`**: Create xsl:import elements based on the XSLT import extension point. The id attribute is used to define the extension point ID.
- **`org.dita.dost.platform.InsertAction`**: Include plug-in conductor content based on the Ant import extension point. The id attribute is used to define the extension point ID.
- **`org.dita.dost.platform.InsertAntActionRelative`**: Include plug-in conductor content based on the relative Ant import extension point. The id attribute is used to define the extension point ID.
- **`org.dita.dost.platform.InsertCatalogActionRelative`**: Include plug-in catalog content based on the catalog import extension point. The id attribute is used to define the extension point ID.
- **`org.dita.dost.platform.ListTranstypeAction`**: Create a pipe-delimited list of supported transformation types.
###### dita:extension attribute
The dita:extension attribute is used to process attributes in elements which are not in the template extension namespace. The value of the attribute is a space-delimited tuple, where the first item is the name of the attribute to process and the second item is the action ID.
Supported values:
- **`depends org.dita.dost.platform.InsertDependsAction`**: The Ant target dependency list is processed to replace all target names that start with an opening brace `{` character and end with a closing brace `}`. The value of the extension point is the ID between the braces.
###### Example
The following plug-in defines `myBuildFile_template.xml` as a new template for extensions, and two new extension points.
```xml normalize-space show-line-numbers show-whitespace
<plugin id="com.example.new-extensions">
  <extension-point id="com.example.new-extensions.pre"
                   name="Custom target preprocess"/>
  <extension-point id="com.example.new-extensions.content"
                   name="Custom target content"/>
  <template file="myBuildFile_template.xml"/>
</plugin>
```
When the plug-in is installed, this will be used to recreate `myBuildFile.xml`, replacing Ant file content based on extension point use.
```xml normalize-space show-line-numbers show-whitespace
<project xmlns:dita="http://dita-ot.sourceforge.net">
  <target name="dita2custom"
     dita:depends="dita2custom.init,
                  {com.example.new-extensions.pre},
                   dita2xhtml"
     dita:extension="depends org.dita.dost.platform.InsertDependsAction">
    <dita:extension id="com.example.new-extensions.content"
                    behavior="org.dita.dost.platform.InsertAction"/>
  </target>
</project>
```
##### Extending an XML catalog file
*You can update either the main DITA-OT XML catalog or the XML catalog that is used by the PDF plug-in. This enables DITA-OT to support new specializations and document-type shells.*
You can use the `dita.specialization.catalog.relative` and `org.dita.pdf2.catalog.relative` extension points to update the DITA-OT catalog files.
> **[REMEMBER]** The `dita.specialization.catalog` extension is deprecated. Use `dita.specialization.catalog.relative` instead.
1. Using the OASIS catalog format, create an XML catalog file that contains only the new values that you want to add to a DITA-OT catalog file.
2. Create a `plugin.xml` file that contains the following content: <plugin id="`plugin-id`"> <feature extension="`extension-point`" file="`file`"/> </plugin>where: `plugin-id` is the plug-in identifier, for example, `com.example.catalog`. `extension-point` is either `dita.specialization.catalog.relative` or `org.dita.pdf2.catalog.relative`. `file` is the name of the new catalog file, for example, `catalog-dita.xml`.
3. Save the new XML catalog file to your plug-in. Be sure that the local file references are relative to the location of the catalog and plug-in.
4. Use the `dita install` subcommand to install the plug-in. [NOTE] For more information, see Installing plug-ins.
###### Example
This example assumes that `catalog-dita.xml` contains an OASIS catalog for any document-type shells inside this plug-in. The catalog entries in `catalog-dita.xml` are relative to the catalog itself; when the plug-in is installed, they are added to the core DITA-OT catalog (with the correct path).
```xml normalize-space show-line-numbers show-whitespace
<plugin id="com.example.catalog">
  <feature extension="dita.specialization.catalog.relative"
           file="catalog-dita.xml"/>
</plugin>
```
##### Adjusting file names in map-first pre-processing
*To dynamically adjust the names and locations of output files in the map-first pre-processing routine (`preprocess2`), you can create a custom plug-in and specify the code that contains your custom rewrite rules.*
For example, set the `result.rewrite-rule.xsl` parameter to specify a bundled XSLT stylesheet that contains your custom rewrite rules.
<?xml version='1.0' encoding='UTF-8'?> <project name="com.example.rewrite.pdf"> <target name="dita2rewrite.pdf.init"> <property name="customization.dir" location="${dita.plugin.com.example.rewrite.pdf.dir}/cfg"/> **<property name="result.rewrite-rule.xsl" value="${dita.plugin.com.example.rewrite.pdf.dir}/custom-rules.xsl"/>** </target> <target name="dita2rewrite.pdf" depends="dita2rewrite.pdf.init, dita2production.pdf, dita2pdf2"/> </project>
Your plug-in would also include a `custom-rules.xsl` file, which might contain templates like this to move all image files to an `images` subdirectory:
<xsl:template match="node() | @*"> <xsl:copy> <xsl:apply-templates select="node() | @*"/> </xsl:copy> </xsl:template> <xsl:template match="file[@format = 'image']/@result"> <xsl:attribute name="{local-name()}" select="concat('images/', .)"/> </xsl:template>
> **[NOTE]** If your rewrite rules are contained in a Java class, you can set the `result.rewrite-rule.class` parameter instead, and pass the name of your Java class in the value attribute. The custom class should implement the `org.dita.dost.module.RewriteRule` interface.
##### Adding Saxon customizations
*Plug-ins can contribute XSLT extension functions and collation URI resolvers. These customizations are automatically configured to work with Saxon when transformations are run using the DITA-OT pipeline task with custom XSLT.*
Plug-ins can provide the following Saxon extensions: Extension functions Collation URI resolvers
Extensions are declared in plug-in-provided JAR files using the Java ServiceLoader feature that looks for service-declaring files in JAR files and loads classes. This requires adding one or more files in the `META-INF/services` directory in plug-in-provided JAR files.
You can create the file manually or generate it dynamically using service elements in Ant jar tasks. See the topics for the different extension types for details.
These extensions use the DITA Open Toolkit Ant pipeline element to wrap xslt elements. You can do this in plug-ins as shown in this excerpt from the DITA Community I18N plugin’s `build.xml` file:<target name="org.dita-community.i18n-saxon-extension-test"> <pipeline message="Test the DITA Community i18n Saxon extension functions" taskname="i18n-extension-function-test"> <xslt in="${dita.plugin.org.dita-community.i18n.dir}/test/xsl/data/test-data.xml" style="${dita.plugin.org.dita-community.i18n.dir}/test/xsl/test-extension-functions.xsl" out="${basedir}/out/extension-function-test-results.xml" > </xslt> </pipeline> </target>
Normal XSLT extensions to built-in transformation types will automatically have the extensions available to them.
The dynamic Saxon configuration is implemented in the class `org.dita.dost.module.XsltModule`, which backs the pipeline/xslt element.
###### Implementing Saxon extension functions
*Plug-ins can contribute Saxon extension functions for use in XSLT transformations run by DITA Open Toolkit.*
Starting with Saxon 9.2, the mechanism for implementing extension functions has changed such that Saxon HE, in particular, can no longer use the older “reflexive” mechanism for finding Java extension functions using a magic URL. Instead, you implement extension functions and then register them directly on the Saxon Configuration object. DITA-OT provides a dynamic mechanism to perform this registration for plug-in-provided extension functions.
To implement extension functions, you must do the following: Add your plug-in’s JAR file in the DITA-OT class path as described in Adding a Java library to the classpath. For each function, implement a class that extends `net.sf.saxon.lib.ExtensionFunctionDefinition`. This class provides the namespace name and function name for the function as well as details about its arguments and so on. See Integrated extension functions in the Saxon documentation. Include a file named `net.sf.saxon.lib.ExtensionFunctionDefinition` in the directory `META-INF/services` in the compiled JAR that your plug-in provides. Each line of the file must be the name of a class that implements `net.sf.saxon.lib.ExtensionFunctionDefinition`: com.example.saxon.functions.Add com.example.saxon.functions.Subtract You can create the file using service elements in an Ant jar task:<jar destfile="${basedir}/target/lib/example-saxon.jar"> [...] <service type="net.sf.saxon.lib.ExtensionFunctionDefinition"> <provider classname="com.example.saxon.functions.Add"/> <provider classname="com.example.saxon.functions.Subtract"/> </service> [...] </jar> In your XSLT transformations, declare the namespace the functions are bound to:<xsl:stylesheet xmlns:xsl="http://www.w3.org/1999/XSL/Transform" xmlns:xs="http://www.w3.org/2001/XMLSchema" **xmlns:eg="http://example.com/saxon-extensions"** version="2.0">
You should then be able to use the extension functions as you would any other function:<xsl:variable name="test" select="**eg:add(1, 2)**"/>
###### Implementing custom Saxon collation URI resolvers
*Plug-ins can provide custom URI resolvers that provide collators for specific collation URIs.*
To do custom sorting and grouping in XSLT, you identify collators using URIs that Saxon resolves to collator implementations. You implement the mapping from collation URIs to collators through custom collation URI resolvers.
For example, the DITA Community I18N plugin provides a custom collator for doing dictionary-based sorting and grouping of Simplified Chinese.
To allow multiple plug-ins to contribute collation URI resolvers, DITA-OT defines a superinterface of Saxon’s `CollationUriResolver` interface, `org.dita.dost.module.saxon.DelegatingCollationUriResolver`, that takes a base resolver.
Implementations of `DelegatingCollationUriResolver` should delegate to their base resolver if they do not resolve the URI specified on the resolve request. When multiple plug-ins provide resolvers it results in a chain of resolvers, ending with the built-in Saxon default resolver.
> **[NOTE]** The order in which plug-ins will be processed during collation URI resolver configuration is variable, so two plug-ins should not try to resolve the same collation URI. In that case the first one configured will be used at run time.
A typical delegating collation URI resolver looks like this:public class DCI18nCollationUriResolver implements DelegatingCollationUriResolver { public static final String DITA_COMMUNITY_I18N_ZH_CNAWARE_COLLATOR = "http://org.dita-community.i18n.zhCNawareCollator"; public static final String LANG_URI_PARAM = "lang"; private CollationURIResolver baseResolver; public DCI18nCollationUriResolver() { super(); this.baseResolver = StandardCollationURIResolver.getInstance(); } public net.sf.saxon.lib.StringCollator resolve(String uri, Configuration configuration) throws XPathException { ZhCnAwareCollator collator = resolveToZhCnAwareCollator(uri, null, configuration); if (null == collator) { return baseResolver.resolve(uri, configuration); } return (StringCollator) collator; } @Override public void setBaseResolver(CollationURIResolver baseResolver) { this.baseResolver = baseResolver; } /* ... Code to evaluate the collation URI and provide the appropriate collator goes here */ }
To implement a custom collation URI resolver: Add your plugin’s JAR file in the DITA-OT class path as described in Adding a Java library to the classpath. Implement an instance of `org.dita.dost.module.saxon.DelegatingCollationUriResolver` as described above. Include a file named `org.dita.dost.module.saxon.DelegatingCollationUriResolver` in the directory `META-INF/services` in the compiled JAR that your plug-in provides. Each line of the file must be the name of a class that implements `org.dita.dost.module.saxon.DelegatingCollationUriResolver`:org.example.i18n.saxon.MyCollationUriResolver You can create the services file using service elements in an Ant jar task:<jar destfile="${basedir}/target/lib/example-saxon.jar"> [...] <service type="org.dita.dost.module.saxon.DelegatingCollationUriResolver"> <provider classname="org.example.i18n.saxon.MyCollationUriResolver"/> </service> [...] </jar> To use the collator in XSLT style sheets, specify the collation URI on xsl:sort elements (or anywhere a collator URI can be specified):<xsl:apply-templates select="word"> <xsl:sort collation="http://org.example.i18n.MyCollator"/> </xsl:apply-templates>
#### Custom HTML plug-ins
*In addition to the basic modifications that can be made with parameter settings and property files, you can create custom HTML plug-ins that bundle custom fonts, JavaScript, and stylesheets; modify the HTML markup, or override other aspects of HTML processing.*
> **[NOTE]** These examples are not intended to be used as-is, but illustrate basic techniques you can use in your own plug-ins. In practise, custom plug-ins often combine several of these approaches.
##### Bundling CSS in a custom HTML plug-in
*You can create a DITA-OT plug-in that provides a custom stylesheet with the typography and colors that define your corporate identity. Coworkers can install this plug-in to ensure consistent HTML output across projects without having to copy the stylesheet to each project.*
This scenario walks through the process of creating a very simple plug-in (`com.example.html5-custom-css`) that creates a new transformation type: html5-custom-css.
The html5-custom-css transformation includes a custom CSS file and sets four parameters to integrate the custom stylesheet in the generated HTML5 output. These parameter settings make the following changes:
- Specify the `css` subfolder of the plug-in as the source directory for custom CSS with `args.cssroot`.
- Specify the name of the custom CSS file with `args.css`. The value of this parameter tells DITA-OT to use the `custom.css` file provided by the plug-in.
- Ensure that the CSS file is copied to the output directory by setting `args.copycss` to yes.
- Set the destination path for CSS files in the output folder with `args.csspath`. CSS files are copied to the root level of the output folder by default. Setting this parameter places CSS files in a dedicated `css` subfolder.
All four parameters are set in the Ant script (`build_html5-custom-css.xml`).
1. In the `plugins` directory, create a directory named `com.example.html5-custom-css`.
2. In the new `com.example.html5-custom-css` directory, create a plug-in configuration file (`plugin.xml`) that declares the new html5-custom-css transformation and its dependencies. Sample `plugin.xml` file <?xml version="1.0" encoding="UTF-8"?> <?xml-model href="https://www.dita-ot.org/rng/plugin.rnc" type="application/relax-ng-compact-syntax"?> <plugin id="com.example.html5-custom-css"> <require plugin="org.dita.html5"/> <transtype name="html5-custom-css" extends="html5" desc="HTML5 with custom CSS"/> <feature extension="ant.import" file="build_html5-custom-css.xml"/> </plugin> [NOTE] This plug-in will extend the default HTML5 transformation, so the require element explicitly defines `org.dita.html5` as a dependency.
3. In the `com.example.html5-custom-css` directory, create a subdirectory named `css`.
4. In the new `css` subdirectory, create a file named `custom.css` with your custom CSS rules. Sample `custom.css` file /* These custom styles extend or override DITA Open Toolkit default styles. */ body { color: #f00; } [TIP] When you first create the plug-in, you may want to include a rule in your custom stylesheet that makes it readily apparent when the custom styles are applied (the example above will change body text to “red”). Once you have verified that the plug-in works as intended, replace the placeholder rule with your own custom styles.
5. In the `com.example.html5-custom-css` root directory, add an Ant script (`build_html5-custom-css.xml`) to define the transformation type. Sample build file: `build_html5-custom-css.xml` <?xml version='1.0' encoding='UTF-8'?> <project> <target name="dita2html5-custom-css" depends="dita2html5-custom-css.init, dita2html5"/> <target name="dita2html5-custom-css.init"> <property name="args.cssroot" location="${dita.plugin.com.example.html5-custom-css.dir}/css"/> <property name="args.css" value="custom.css"/> <property name="args.copycss" value="yes"/> <property name="args.csspath" value="css"/> </target> </project>
> **[TIP]** The files for this sample plug-in are included in the DITA-OT installation directory under `docsrc/samples/plugins/com.example.html5-custom-css/` and on GitHub.
The plug-in directory has the following layout and files:
```
com.example.html5-custom-css
├── build_html5-custom-css.xml
├── css
│   └── custom.css
└── plugin.xml
```
1. Use the `dita install` subcommand to install the plug-in. [NOTE] For more information, see Installing plug-ins.
2. Build output with the new transformation type to verify that the plug-in works as intended. `dita` `--input`=`my.ditamap` `--format`=html5-custom-css
3. Refine the styles in your `custom.css` file as necessary.
##### Embedding web fonts in HTML output
*A custom plug-in can be created to generate HTML output that uses custom fonts for enhanced typographic features, extended character sets or a unique corporate identity.*
This scenario walks through the process of creating a very simple plug-in (`com.example.html5-webfont`) that creates a new transformation type: html5-webfont.
The html5-webfont transformation includes a custom CSS file and sets five parameters to integrate font links and a custom stylesheet in the generated HTML5 output. These parameter settings make the following changes:
- Specify a file that links to the font from the document head with `args.hdf`.
- Specify the `css` subfolder of the plug-in as the source directory for custom CSS with `args.cssroot`.
- Specify the name of the custom CSS file with `args.css`. The value of this parameter tells DITA-OT to use the `custom.css` file provided by the plug-in.
- Ensure that the CSS file is copied to the output directory by setting `args.copycss` to yes.
- Set the destination path for CSS files in the output folder with `args.csspath`. CSS files are copied to the root level of the output folder by default. Setting this parameter places CSS files in a dedicated `css` subfolder.
All five parameters are set in the Ant script (`build_html5-webfont.xml`).
1. In the `plugins` directory, create a directory named `com.example.html5-webfont`.
2. In the new `com.example.html5-webfont` directory, create a plug-in configuration file (`plugin.xml`) that declares the new html5-webfont transformation and its dependencies. Sample `plugin.xml` file <?xml version="1.0" encoding="UTF-8"?> <?xml-model href="https://www.dita-ot.org/rng/plugin.rnc" type="application/relax-ng-compact-syntax"?> <plugin id="com.example.html5-webfont"> <require plugin="org.dita.html5"/> <transtype name="html5-webfont" extends="html5" desc="HTML5 with Noto Sans webfont"/> <feature extension="ant.import" file="build_html5-webfont.xml"/> </plugin> [NOTE] This plug-in will extend the default HTML5 transformation, so the require element explicitly defines `org.dita.html5` as a dependency.
3. In the `com.example.html5-webfont` directory, create a subdirectory named `include`.
4. In the new `include` subdirectory, create a file named `webfont.hdf.xml` with your custom font links. Sample `webfont.hdf.xml` file <div> <link href="https://fonts.googleapis.com/css?family=Noto+Sans" rel="stylesheet"/> </div> This example uses the Noto Sans font. You can use multiple fonts by creating additional link references in this file. The division wrapper will be discarded when generating HTML files, and the contents will be inserted into the head element of each page.
5. In the `com.example.html5-webfont` directory, create a subdirectory named `css`.
6. In the new `css` subdirectory, create a file named `custom.css` with the stylesheet rules that apply the custom `font-family` to the desired elements. Sample `custom.css` file body { font-family: 'Noto Sans', sans-serif; } This example uses Noto Sans for all body content. In practice, you would normally use different fonts for headings, body content, tables, etc. by creating additional rules in your CSS file.
7. In the `com.example.html5-webfont` root directory, add an Ant script (`build_html5-webfont.xml`) to define the transformation type. Sample build file: `build_html5-webfont.xml` <?xml version='1.0' encoding='UTF-8'?> <project> <target name="dita2html5-webfont" depends="dita2html5-webfont.init, dita2html5"/> <target name="dita2html5-webfont.init"> <property name="args.hdf" location="${dita.plugin.com.example.html5-webfont.dir}/include/webfont.hdf.xml"/> <property name="args.cssroot" location="${dita.plugin.com.example.html5-webfont.dir}/css"/> <property name="args.css" value="custom.css"/> <property name="args.copycss" value="yes"/> <property name="args.csspath" value="css"/> </target> </project>
> **[TIP]** The files for this sample plug-in are included in the DITA-OT installation directory under `docsrc/samples/plugins/com.example.html5-webfont/` and on GitHub.
The plug-in directory has the following layout and files:
```
com.example.html5-webfont
├── build_html5-webfont.xml
├── css
│   └── custom.css
├── include
│   └── webfont.hdf.xml
└── plugin.xml
```
1. Use the `dita install` subcommand to install the plug-in. [NOTE] For more information, see Installing plug-ins.
2. Build output with the new transformation type to verify that the plug-in works as intended. `dita` `--input`=`my.ditamap` `--format`=html5-webfont
3. Refine the styles in your `custom.css` file to adjust the font usage as necessary.
##### Inserting JavaScript in generated HTML
*JavaScript code can be bundled in a custom plug-in and automatically inserted into the generated HTML pages to enable web analytics or dynamic content delivery.*
This scenario walks through the process of creating a very simple plug-in (`com.example.html5-javascript`) that creates a new transformation type: html5-javascript.
The html5-javascript transformation includes a custom page footer file with a JavaScript tracking snippet and sets the `args.ftr` parameter to integrate the script content in the HTML5 footer element of the generated pages.
> **[NOTE]** This example inserts a tracking snippet for Google Analytics, but the basic approach is the same for other analytics platforms or similar use cases that require custom JavaScript.
1. In the `plugins` directory, create a directory named `com.example.html5-javascript`.
2. In the new `com.example.html5-javascript` directory, create a plug-in configuration file (`plugin.xml`) that declares the new html5-javascript transformation and its dependencies. Sample `plugin.xml` file <?xml version="1.0" encoding="UTF-8"?> <?xml-model href="https://www.dita-ot.org/rng/plugin.rnc" type="application/relax-ng-compact-syntax"?> <plugin id="com.example.html5-javascript"> <require plugin="org.dita.html5"/> <transtype name="html5-javascript" extends="html5" desc="HTML5 with embedded JavaScript"/> <feature extension="ant.import" file="build_html5-javascript.xml"/> </plugin> [NOTE] This plug-in will extend the default HTML5 transformation, so the require element explicitly defines `org.dita.html5` as a dependency.
3. In the `com.example.html5-javascript` directory, create a subdirectory named `include`.
4. In the new `include` subdirectory, create a file named `javascript.ftr.xml` with your custom JavaScript code. Sample `javascript.ftr.xml` file <div> <!-- Google Analytics --> <script> console.log('Adding Google Analytics tracker'); (function(i,s,o,g,r,a,m){i['GoogleAnalyticsObject']=r;i[r]=i[r]||function(){ (i[r].q=i[r].q||[]).push(arguments)},i[r].l=1*new Date();a=s.createElement(o), m=s.getElementsByTagName(o)[0];a.async=1;a.src=g;m.parentNode.insertBefore(a,m) })(window,document,'script','https://www.google-analytics.com/analytics.js','ga'); ga('create', 'UA-XXXXX-Y', 'auto'); ga('send', 'pageview'); </script> <!-- End Google Analytics --> </div> The division wrapper will be discarded when generating HTML files, and the contents will be inserted into the footer element of each page. The file contents must be well-formed XML. If your JavaScript snippets include attributes without values (such as the `async` script attribute), use valid XML syntax to define the empty attribute: Instead of: <script> <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script> </script> use: <script> <script id="MathJax-script" **async=""** src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script> </script>
5. In the `com.example.html5-javascript` root directory, add an Ant script (`build_html5-javascript.xml`) to define the transformation type and set the path to the JavaScript footer file created in the previous step. Sample build file: `build_html5-javascript.xml` <?xml version='1.0' encoding='UTF-8'?> <project> <target name="dita2html5-javascript" depends="dita2html5-javascript.init, dita2html5"/> <target name="dita2html5-javascript.init"> <property name="args.ftr" location="${dita.plugin.com.example.html5-javascript.dir}/include/javascript.ftr.xml"/> </target> </project> [NOTE] When defining the path to the footer file from the Ant script, use the plug-in directory property with the `plugin-id` as shown in the example above: `${dita.plugin.plugin-id.dir}`.
> **[TIP]** The files for this sample plug-in are included in the DITA-OT installation directory under `docsrc/samples/plugins/com.example.html5-javascript/` and on GitHub.
The plug-in directory has the following layout and files:
```
com.example.html5-javascript
├── build_html5-javascript.xml
├── include
│   └── javascript.ftr.xml
└── plugin.xml
```
1. Use the `dita install` subcommand to install the plug-in. [NOTE] For more information, see Installing plug-ins.
2. Build output with the new transformation type to verify that the plug-in works as intended. `dita` `--input`=`my.ditamap` `--format`=html5-javascript
3. Open one of the generated HTML topic files in a modern web browser and check the JavaScript Console. When the page is loaded, Adding Google Analytics tracker will appear on the console to verify that the sample script is loaded.
4. Remove the `console.log` debugging message from the sample JavaScript code, and replace the `'UA-XXXXX-Y'` placeholder string with the tracking ID of the Google Analytics property you wish to track.
> **[TIP]** This example places the JavaScript code in the page footer to ensure that page display is not delayed while the script is loaded. If your JavaScript code supports pre-loading and your application targets modern browsers that recognize the `async` script attribute, you may prefer to insert the JavaScript snippet in the head element of the generated HTML files using the `args.hdf` parameter instead.
#### Custom PDF plug-ins
*In most cases, PDF output should be customized by creating custom DITA-OT plug-ins that build on the default DITA to PDF transformation. PDF plug-ins can customize covers and page layouts, modify formatting, override the logic of the default PDF plug-in, and much more.*
##### Types of custom PDF plug-ins
*There are two common types of plug-ins: A plug-in that simply sets the DITA-OT parameters to be used when a PDF is generated, and a plug-in that overrides aspects of the base DITA-OT PDF transformation. A plug-in can, of course, do both of these things.*
###### Plug-in that only provides DITA-OT parameters
You might want to build a transformation type that uses a transformation as-is; however, you might want to ensure that certain DITA-OT parameters are used. For an example of this approach, see Setting parameters with plug-ins.
###### Plug-in that overrides the base PDF transformation
Production uses of DITA-OT typically rely on a custom PDF plug-in to render PDFs that are styled to match corporate or organizational guidelines. Such customization plug-ins often override the following aspects of DITA-OT default output:
- Generated text strings
- XSL templates
- XSL-FO attribute sets
##### PDF plug-in structure
*In cases that require substantial customizations, it is often useful to organize the files in a folder structure that mimics the hierarchy of the default PDF plug-in.*
> **[NOTE]** For simpler customizations, you may want to structure your plug-in differently, but the information in this topic may help you to locate the files you need to customize.
The original Idiom plug-in used its own extension mechanism to provide overrides to the PDF transformation. With this approach, a dedicated `Customization` folder within the plug-in was used as a customization layer to store files that override the default behavior.
While this method is no longer recommended, the same organization principles can be used in custom PDF plug-ins to facilitate comparisons with the default settings in the base PDF plug-in and make it easier to migrate customizations to new toolkit versions.
![Default Customization folder content](d10729e21580)
To begin creating a new custom plug-in, you can copy the contents of the customization layer template in `plugins/org.dita.pdf2/Customization` to a new folder that will serve as your new custom plug-in folder, such as `plugins/com.company.pdf`.
To mimic the hierarchy of the default PDF plug-in, you may want to add a `cfg/` subfolder and move the contents of the `fo/` folder to `cfg/fo/`.
DITA-OT provides template files that you can start with throughout the `Customization` directory structure. These files end in the suffix `.orig` (for example, `catalog.xml.orig`). To enable these files, remove the `.orig` suffix from the copies in your new custom plug-in folder. (For example, rename `catalog.xml.orig` to `catalog.xml`).
You can then make modifications to the copy in your custom plug-in folder, and copy any other files from the default PDF plug-in that you need to override, such as the page layouts in `layout-masters.xsl`, or the `font-mappings.xml` file that tells your PDF renderer which fonts to use and where to find them.
> **[IMPORTANT]** Wherever possible, avoid copying entire XSL files from the PDF2 plug-in to your custom plug-in. Instead, copy only the specific attribute sets and templates that you want to override. For details, see Plug-in coding conventions.
Things you can currently override include:
- Custom XSL via `xsl/custom.xsl` and `attrs/custom.xsl`
- Layout overrides via `layout-masters.xsl`
- Font overrides via `font-mappings.xml`
- Per-locale variable overrides via `common/vars/[language].xml`
- I18N configuration via `i18n/[language].xml`
- Index configuration via `index/[language].xml`
When customizing any of these areas, modify the relevant file(s) in your custom plug-in folder. Then, to enable the changes in the publishing process, you find the corresponding entry for each file you modified in the `catalog.xml` file.
It should look like this:
```xml
<!--uri name="cfg:fo/attrs/custom.xsl" uri="fo/attrs/custom.xsl"/-->
```
Remove the comment markers `!--` and `--` to enable the change:
```xml
<uri name="cfg:fo/attrs/custom.xsl" uri="fo/attrs/custom.xsl"/>
```
Your customization should now be enabled as part of the publishing process.
![Sample custom plug-in structure](d10729e21724)
When your custom plug-in is installed, the files in its subfolders will override the out-of-the-box settings from their counterparts in `org.dita.pdf2/cfg/fo/attrs` and `org.dita.pdf2/xsl/fo`.
The following topics describe the contents of the base PDF plug-in subfolders and provide additional information on customizing various aspects of the default PDF output.
###### Custom artwork
*The `common/artwork` folder houses custom artwork files that override the standard icons in `org.dita.pdf2/cfg/common/artwork`.*
These files are used to graphically identify different types of DITA note element.
The mapping between note type and graphic is contained in the common variables file `org.dita.pdf2/cfg/common/vars/commonvariables.xml`.
The variables that control note graphics all follow the form
```xml
<variable id="{type} Note Image Path"> {path to image file} </variable>
```
where `{type}` contains a possible value for the note type attribute and `{path to image file}` is the path to the note icon image.
###### Index configuration
*The `common/index` folder houses custom index definition files that override the standard definitions in `org.dita.pdf2/cfg/common/index`.*
Each file contains data for a single language, and should take that language’s ISO 639-1 language designator as its name (for example, `pt.xml` for Portuguese). If necessary, locale-specific customizations can be provided by adding a region designator to the file name (for example, `pt_BR.xml` for Brazilian Portuguese).
The index files consist of index.group elements which contain sorting information on one or more characters. Index groups are listed in sort order (“specials” before numbers, numbers before the letter ‘A‘, etc), and the char.set entries they contain are also listed in sort order (uppercase before lowercase).
The best way to start editing a custom index file is by making a copy of the original from `org.dita.pdf2/cfg/common/index` and making changes as desired.
In order to apply a custom index definition to your publishing outputs, edit `catalog.xml` and uncomment the appropriate entry in the “Index configuration override entries” section.
###### Variable overrides
*The `common/vars` folder houses custom variable definitions that override the standard definitions in `org.dita.pdf2/cfg/common/vars`.*
As with index configuration, each file contains data for a single language, and should take that language’s ISO 639-1 language designator as its name.
Variable files contain a set of variable elements, identified by their id attribute. The variable definitions are used to store static text that is used as part of the published outputs. For example, page headers, hyperlinks, etc. The id attribute for each variable should make it clear how the variable text is being used.
Some variables contain param elements which indicate parameter values that are substituted at publish time by the XSL. For example, a page number that is being generated as part of the publishing process might be identified by `<param ref-name="number"/>` When editing or translating a variable file, these should be included in the translation, though they can be moved and rearranged within the variable content as needed.
The best way to start editing a custom variables file is by making a copy of the original from `org.dita.pdf2/cfg/common/vars` and making changes as desired. When adding a new language, start from an existing language’s list of variables and translate each entry as needed.
Note that unchanged variable elements can be omitted: the custom variables file need only include those variable elements which you have modified. Variables not found in the custom file will are taken from the standard variable files.
Applying a custom variable does not require modifying the `catalog.xml` file. The publishing process will automatically use any custom variables definitions in place of the original ones.
###### Custom attributes
*The `fo/attrs` folder houses custom attribute configuration files that override the standard attributes in `org.dita.pdf2/cfg/fo/attrs`.*
These files define the appearance of different elements in XML assets when they are rendered to PDF output. The different DITA elements are organized into files by element type – index-related definitions in `index-attr.xsl`, table-related definitions in `tables-attr.xsl`, etc.
The XSL attribute sets defined in these files can be used to override the presentation of DITA elements, including font size, color, spacing, etc.
###### Internationalization configuration
*The `fo/i18n` folder houses custom internationalization files that override the standard configurations in `org.dita.pdf2/cfg/fo/i18n`.*
As with index configuration and variable overrides, each file contains data for a single language, and should take that language’s ISO 639-1 language designator as its name.
Each configuration file contains mappings of certain symbols to the Unicode codepoint which should be used to represent them in the given locale.
The best way to start editing a custom configuration is by making a copy of the original from `org.dita.pdf2/cfg/fo/i18n` and making changes as desired.
In order to apply a custom configuration to your publishing outputs, edit `catalog.xml` and uncomment the appropriate entry in the “I18N configuration override entries” section.
###### Custom stylesheets
*The `fo/xsl` folder houses custom stylesheet files that override the default stylesheets in `org.dita.pdf2/xsl/fo`.*
You can use custom stylesheets to implement additional processing routines or adjust the output generated by the default toolkit processing.
##### Example: Creating a simple PDF plug-in
*This scenario walks through the process of creating a very simple plug-in (`com.example.print-pdf`) that creates a new transformation type: print-pdf.*
The print-pdf transformation has the following characteristics:
- Uses A4 paper
- Renders figures with a title at the top and a description at the bottom
- Removes the period after the number for an ordered-list item
- Use em dashes as the symbols for unordered lists
1. In the `plugins` directory, create a directory named `com.example.print-pdf`.
2. In the new `com.example.print-pdf` directory, create a plug-in configuration file (`plugin.xml`) that declares the new print-pdf transformation and its dependencies. `plugin.xml` file <?xml version="1.0" encoding="UTF-8"?> <?xml-model href="https://www.dita-ot.org/rng/plugin.rnc" type="application/relax-ng-compact-syntax"?> <plugin id="com.example.print-pdf"> <require plugin="org.dita.pdf2"/> <transtype name="print-pdf" extends="pdf" desc="PDF on A4 paper"/> <feature extension="dita.transtype.print" value="print-pdf"/> <feature extension="ant.import" file="integrator.xml"/> </plugin>
3. Add an Ant script (`integrator.xml`) to define the transformation type. `integrator.xml` file <?xml version='1.0' encoding='UTF-8'?> <project> <target name="dita2print-pdf" depends="dita2print-pdf.init, dita2pdf2"/> <target name="dita2print-pdf.init"> <property name="customization.dir" location="${dita.plugin.com.example.print-pdf.dir}/cfg"/> </target> </project>
4. In the new plug-in directory, add a `cfg/catalog.xml` file that specifies the custom XSLT style sheets. `cfg/catalog.xml` file <?xml version="1.0" encoding="UTF-8"?> <catalog prefer="system" xmlns="urn:oasis:names:tc:entity:xmlns:xml:catalog"> <uri name="cfg:fo/attrs/custom.xsl" uri="fo/attrs/custom.xsl"/> <uri name="cfg:fo/xsl/custom.xsl" uri="fo/xsl/custom.xsl"/> </catalog>
5. Create the `cfg/fo/attrs/custom.xsl` file, and add attribute and variable overrides to it. For example, add the following variables to change the page size to A4. `cfg/fo/attrs/custom.xsl` file <?xml version="1.0" encoding="UTF-8"?> <xsl:stylesheet xmlns:xsl="http://www.w3.org/1999/XSL/Transform" version="2.0"> <!-- Change page size to A4 --> <xsl:variable name="page-width">210mm</xsl:variable> <xsl:variable name="page-height">297mm</xsl:variable> </xsl:stylesheet>
6. Create the `cfg/fo/xsl/custom.xsl` file, and add XSLT overrides to it. For example, the following code changes the rendering of figure elements. `cfg/fo/xsl/custom.xsl` file <?xml version="1.0" encoding="UTF-8"?> <xsl:stylesheet xmlns:xsl="http://www.w3.org/1999/XSL/Transform" xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:fo="http://www.w3.org/1999/XSL/Format" version="2.0"> <!-- Move figure title to top and description to bottom --> <xsl:template match="*[contains(@class,' topic/fig ')]"> <fo:block xsl:use-attribute-sets="fig"> <xsl:call-template name="commonattributes"/> <xsl:if test="not(@id)"> <xsl:attribute name="id"> <xsl:call-template name="get-id"/> </xsl:attribute> </xsl:if> <xsl:apply-templates select="*[contains(@class,' topic/title ')]"/> <xsl:apply-templates select="*[not(contains(@class,' topic/title ') or contains(@class,' topic/desc '))]"/> <xsl:apply-templates select="*[contains(@class,' topic/desc ')]"/> </fo:block> </xsl:template> </xsl:stylesheet>
7. Create an English-language variable-definition file (`cfg/common/vars/en.xml`) and make any necessary modifications to it. For example, the following code removes the period after the number for an ordered-list item; it also specifies that the bullet for an unordered list item should be an em dash. `cfg/common/vars/en.xml` file <?xml version="1.0" encoding="UTF-8"?> <variables> <!-- Remove dot from list number --> <variable id="Ordered List Number 1"> <param ref-name="number"/> </variable> <!-- Change unordered list bullet to an em dash --> <variable id="Unordered List bullet 1">&#x2014;</variable> </variables>
> **[TIP]** The files for this sample plug-in are included in the DITA-OT installation directory under `docsrc/samples/plugins/com.example.print-pdf/` and on GitHub.
The plug-in directory has the following layout and files:
```
com.example.print-pdf
├── cfg
│   ├── catalog.xml
│   ├── common
│   │   └── vars
│   │       └── en.xml
│   └── fo
│       ├── attrs
│       │   └── custom.xsl
│       └── xsl
│           └── custom.xsl
├── integrator.xml
└── plugin.xml
```
1. Use the `dita install` subcommand to install the plug-in. [NOTE] For more information, see Installing plug-ins.
2. Build output with the new transformation type to verify that the plug-in works as intended. `dita` `--input`=`my.ditamap` `--format`=print-pdf
##### Resources for custom PDF plug-ins
*There are several external resources that can help you generate and refine custom PDF plug-ins for DITA Open Toolkit.*
###### PDF Plugin Generator
This online tool, developed and maintained by Jarno Elovirta, enables you to generate a PDF customization plug-in automatically.
The application at dita-generator.elovirta.com walks you through the process of creating a custom PDF plug-in and allows you to adjust a variety of settings for your PDF output. For example, you can:
- Define the target environment by selecting a version of DITA-OT
- Select the XSL formatting engine (FOP, Antenna House Formatter, or RenderX XEP)
- Specify page size, columns, and margins
- Select from (limited) options for headers and footers
- Specify layout options for chapters
- Select formatting for the following publication components: For each component, you can specify:
  - Normal text
  - Headings (levels one through four)
  - Titles for sections and examples
  - Tables and figures
  - Notes and examples
  - Lists (unordered, ordered, and definition)
  - Code blocks and pre-formatted text
  - Inline elements such as links and trademarks
  - Font family, size, weight, and style
  - Color and background color
  - Alignment, indentation, spacing, and padding
> **[TIP]** The PDF Plugin Generator should be your first stop as you start developing a brand-new PDF customization plug-in.
###### DITA for Print: A DITA Open Toolkit Workbook (Second Edition, 2017)
Authored by Leigh W. White, DITA Specialist at IXIASOFT, and published by XML Press, DITA for Print walks readers through developing a PDF customization from scratch.
Here is an excerpt from the back cover:
This is an excellent, long-needed resource that was initially developed in 2013 for DITA-OT 1.8.
The second edition has been revised to cover DITA Open Toolkit Version 2, including customizing the DITA 1.3 troubleshooting topic type, localization strings, bookmarks, and the new back-cover functionality.
> **[IMPORTANT]** The first edition of DITA for Print recommended copying entire files from the PDF2 plug-in to your custom plug-in. The DITA-OT project — and the second edition of the book — do not recommend this practice. Instead, you should copy only the specific attribute sets and templates that you want to override. Following this practice will more cleanly isolate your customizations from the DITA-OT code, which will make it easier for you to update your plug-ins to work with future versions of DITA-OT.
###### DITA for Practitioners: Volume 1, Architecture and Technology (2012)
Authored by Eliot Kimber and published by XML Press, this seminal resource contains a chapter dedicated to DITA Open Toolkit: “Running, Configuring, and Customizing the Open Toolkit”. In addition to a robust overview of DITA-OT customization and extension, the chapter contains a detailed example of customizing a PDF plug-in to specify 7" × 10" paper size and custom fonts for body text and headers.
The DITA-OT chapter in DITA for Practitioners: Volume 1 was written for DITA-OT 1.5.4, which was the latest stable version at the time it was written.
#### Globalizing DITA content
*The DITA standard supports content that is written in or translated to any language. In general, DITA Open Toolkit passes content through to the output format unchanged. DITA-OT uses the values for the xml:lang and dir attributes that are set in the source content to provide globalization support. You can create custom plug-ins to support additional languages.*
##### Globalization support
*DITA Open Toolkit supports globalization with generated text strings, index sorting, and bi-directional text.*
Generated text Generated text is text that is rendered automatically in the output that is generated by DITA-OT; this text is not located in the DITA source files. The following are examples of generated text: The word “Chapter” in a PDF file. The phrases “Related concepts”, “Related tasks”, and “Related reference” in HTML output. Index sorting DITA-OT can use only a single language to sort indexes. Bi-directional text DITA-OT contains style sheets (CSS files) that support both left-to-right (LTR) and right-to-left (RTL) languages in HTML-based transformations. PDF supports both LTR and RTL rendering based on the document language. The dir attribute can be used to override the default rendering direction. When DITA-OT generates output, it takes the first value that it encounters for the xml:lang attribute, and uses that value to create generated text, sort index entries, and determine which default CSS file is used. If no value for the xml:lang attribute is found, the toolkit defaults to U.S. English. You can use the Configuration properties to change the default language.
##### Supported languages
*The following languages are supported for PDF and HTML-based output.*
> **[NOTE]** While language codes listed below use the conventional capitalization style of "aa-BB" and "aa-Script-BB", DITA-OT processing is not case sensitive when reading these values from the xml:lang attribute.
**Supported languages**
|Language|Language code|Notes|
|-|-|-|
|العربية (Arabic)|ar or ar-EG|Defaults to right-to-left presentation.|
|Беларуская (Belarusian)|be or be-BY||
|Bosanski (Bosnian)|bs or bs-BA||
|Български (Bulgarian)|bg or bg-BG||
|Català (Catalan)|ca-ES||
|简体中文 (Simplified Chinese)|zh-CN or zh-Hans|PDF index is not properly collated by default.|
|繁體中文 (Traditional Chinese)|zh-TW or zh-Hant|PDF index is not properly collated by default.|
|Hrvatski (Croatian)|hr or hr-HR||
|Čeština (Czech)|cs or cs-CZ||
|Dansk (Danish)|da or da-DK||
|Nederlands (Dutch)|nl or nl-NL|Subset of generated text also available for Belgian Dutch (nl-BE)|
|English (US)|en or en-US|Subset of generated text also available for British English (en-GB) and Canadian English (en-CA)|
|Eesti (Estonian)|et or et-EE||
|Suomi (Finnish)|fi or fi-FI||
|Français (French)|fr or fr-FR|Subset of generated text also available for Belgian French (fr-BE), Canadian French (fr-CA), and Swiss French (fr-CH)|
|Deutsch (German)|de or de-DE|Subset of generated text also available for Swiss German (de-CH)|
|Ελληνικά (Greek)|el or el-GR||
|עברית (Hebrew)|he or he-IL|Defaults to right-to-left presentation.|
|हिन्दी (Hindi)|hi or hi-HI||
|Magyar (Hungarian)|hu or hu-HU||
|Íslenska (Icelandic)|is or is-IS||
|Bahasa Indonesia (Indonesian)|id or id-ID||
|Italiano (Italian)|it or it-IT|Subset of generated text also available for Swiss Italian (it-CH)|
|日本語 (Japanese)|ja or ja-JP|PDF index is not properly collated by default.|
|Қазақша (Kazakh)|kk or kk-KZ||
|한국어 (Korean)|ko or ko-KR||
|Latviešu (Latvian)|lv or lv-LV||
|Lietuvių (Lithuanian)|lt or lt-LT||
|Македонски (Macedonian)|mk or mk-MK||
|Bahasa Melayu (Malay)|ms or ms-MY||
|Crnogorski (Montenegrin)|sr-Latn-ME||
|Norsk (Norwegian)|no or no-NO||
|Polski (Polish)|pl or pl-PL||
|Português (Portuguese)|pt or pt-PT||
|Português do Brasil (Brazilian Portuguese)|pt-BR||
|Română (Romanian)|ro or ro-RO||
|Русский (Russian)|ru or ru-RU||
|Српски (Serbian - Cyrillic script)|sr, sr-CS, sr-RS, or sr-SP||
|Srpski (Serbian - Latin script)|sr-Latn-RS||
|Slovenčina (Slovak)|sk or sk-SK||
|Slovenščina (Slovenian)|sl or sl-SI||
|Español (Spanish)|es or es-ES|Also supported using es-419 (Latin American Spanish).|
|Svenska (Swedish)|sv or sv-SE||
|ภาษาไทย (Thai)|th or th-TH||
|Türkçe (Turkish)|tr or tr-TR||
|Українська (Ukrainian)|uk or uk-UA||
|اردو (Urdu)|ur or ur-PK|Defaults to right-to-left presentation.|
|Tiếng Việt (Vietnamese)|vi or vi-VN||
##### Customizing generated text
*Generated text is the term for strings that are automatically added by the build process, such as the word “Note” before the contents of a note element.*
`dita.xsl.strings` Add new strings to generated text file. The generated text extension point is used to add new strings to the default set of generated text from **org.dita.base** for any non-PDF transformation type and from **org.dita.pdf2** for PDF. It also creates the gentext element in the intermediate files used by the toolkit. There are several reasons you may want to use the `dita.strings.xsl` extension point: It can be used to add new text for your own processing extensions; for example, it could be used to add localized versions of the string “User response” to aid in rendering troubleshooting information. It can be used to override the default strings in the toolkit; for example, it could be used to reset the English string “Figure” to “Fig.” It can be used to add support for new languages. For example, it could be used to add support for Vietnamese or Gaelic; it could also be used to support a new variant of a previously supported language, such as Australian English.
If two plug-ins define the same string or add support for the same language using different values, the result will be non-deterministic. In other words, when the same content is processed multiple times, you may get inconsistent generated text results. This is because the toolkit cannot determine which string to use, since more than one match is found. Avoid this possibility by ensuring that only one plug-in defines or overrides string values for each string in each language. Also consider using a naming convention for attributes used to look up the string value by using the ID or purpose of your plug-in.
Generated strings are available to the `getVariable` template used in many DITA-OT XSLT files.
Prior to DITA-OT 3.7, there were two different XML structures for adding or modifying generated text (gentext). The base plug-in **org.dita.base** and any custom overrides defined via the `dita.strings.xsl` extension point used a root element strings, with individual strings in str elements with name attributes. This format was previously used for HTML, and all other output formats except PDF.
![Base strings file structure prior to DITA-OT 3.7](d10729e24127)
The PDF plug-in **org.dita.pdf2** used a root element vars with an XML namespace, and strings in variable elements with id attributes.
![PDF2 strings file structure prior to DITA-OT 3.7](d10729e24151)
Starting with DITA-OT 3.7, these structures have been deprecated and replaced with a new unified format. All files now use variables as the root element, with the variable elements previously used in PDF strings. The new format supports the XSL parameters used by the earlier PDF strings format to pass dynamic information such as chapter numbers or figure titles.
![New common variable format as of DITA-OT 3.7](d10729e24170)
The old formats are still supported, but plug-in developers should update any generated text files to reflect the new structure, as support for the old formats may be removed in a future release. #3817
###### Adding new strings
*Add new generated strings to your plug-in for the toolkit to include in your output.*
1. Copy this file to your plug-in.
  - non-PDF output: `plugins/org.dita.base/xsl/common/strings.xml`
  - PDF output: `plugins/org.dita.pdf2/cfg/common/vars/strings.xml`
2. In your plug-in, edit `strings.xml` to contain references to the language files for which you are providing custom strings. The `en-US` language must be present; other language files are optional. <?xml version="1.0" encoding="UTF-8"?> <!-- Provide strings for my plug-in; this plug-in supports English, Icelandic, and Russian. --> <langlist> <lang xml:lang="en" filename="my-added-strings-en-us.xml"/> <lang xml:lang="en-US" filename="my-added-strings-en-us.xml"/> <lang xml:lang="is" filename="my-added-strings-is-is.xml"/> <lang xml:lang="is-IS" filename="my-added-strings-is-is.xml"/> <lang xml:lang="ru" filename="my-added-strings-ru-ru.xml"/> <lang xml:lang="ru-RU" filename="my-added-strings-ru-ru.xml"/> </langlist>
3. In `xsl/common` or `cfg/common/vars`, create a new file called `my-added-strings-en-us.xml`. <?xml version="1.0" encoding="UTF-8"?> <variables> </variables>
4. For each new string you want, add a variable element with an id attribute and the text you want the toolkit to use. The id attribute value must be unique in the file and should reflect the purpose of the generated text. The toolkit uses the text found inside the element when inserting generated text. <?xml version="1.0" encoding="UTF-8"?> <variables> <variable id="String1">English generated text</variable> <variable id="Another String">Another string in English</variable> </variables>
5. Repeat step 3 and step 4 for each language.
6. Update your `plugin.xml` file to extend the strings available. <plugin id="com.example.your-plugin"> <feature extension="dita.xsl.strings" file="xsl/common/strings.xml"/> </plugin> Your custom strings are available to your stylesheets. For example, if processing in a context where the xml:lang value is `en-US`, the following call returns “Another string in English” because it was defined as the text for the variable with id value of `Another String` in step 4. <xsl:call-template name="getVariable"> <xsl:with-param name="id" select="'Another String'"/> </xsl:call-template> You can also use the same strings in multiple languages by assigning a file with common strings to each language in addition to the language-specific custom strings files. <?xml version="1.0" encoding="UTF-8"?> <langlist> <lang xml:lang="en" filename="my-added-strings-en-us.xml"/> <lang xml:lang="en-US" filename="my-added-strings-en-us.xml"/> **<lang xml:lang="en" filename="my-added-strings-mul.xml"/>** **<lang xml:lang="en-US" filename="my-added-strings-mul.xml"/>** <lang xml:lang="is" filename="my-added-strings-is-is.xml"/> <lang xml:lang="is-IS" filename="my-added-strings-is-is.xml"/> **<lang xml:lang="is" filename="my-added-strings-mul.xml"/>** **<lang xml:lang="is-IS" filename="my-added-strings-mul.xml"/>** <lang xml:lang="ru" filename="my-added-strings-ru-ru.xml"/> <lang xml:lang="ru-RU" filename="my-added-strings-ru-ru.xml"/> **<lang xml:lang="ru" filename="my-added-strings-mul.xml"/>** **<lang xml:lang="ru-RU" filename="my-added-strings-mul.xml"/>** </langlist>
###### Overriding strings
*Override the default strings in the toolkit when you want to replace an existing string with one of your own; for example, it could be used to reset the English string “Figure” to “Fig.”*
1. Copy this file to your plug-in.
  - non-PDF output: `plugins/org.dita.base/xsl/common/strings.xml`
  - PDF output: `plugins/org.dita.pdf2/cfg/common/vars/strings.xml`
2. In your plug-in, edit `strings.xml` to contain references to the language files you want to override. <?xml version="1.0" encoding="UTF-8"?> <!-- Provide strings for my plug-in; this plug-in supports English and German. --> <langlist> <lang xml:lang="en" filename="strings-en-us.xml"/> <lang xml:lang="en-US" filename="strings-en-us.xml"/> <lang xml:lang="de" filename="strings-de-de.xml"/> <lang xml:lang="de-DE" filename="strings-de-de.xml"/> </langlist>
3. Copy the language file from you want to override. Paste it into your plug-in's `xsl/common` or `cfg/common/vars` directory. Language files are found in:
  - non-PDF output: `plugins/org.dita.base/xsl/common/`
  - PDF output: `plugins/org.dita.pdf2/cfg/common/vars/`
4. Open the language file. Remove all of the variables except those you want to override. By removing the variables you will not override, you limit where variables are defined in the toolkit while making your file easier to maintain.
5. Change the contents of the variable to your desired text. Do not modify the id attribute. <variables> <variable id="Figure">Fig.</variable> </variables>
6. Update your `plugin.xml` file to extend the strings available. <plugin id="com.example.your-plugin"> <feature extension="dita.xsl.strings" file="xsl/common/strings.xml"/> </plugin> Your overrides are available to your stylesheets. For example, if processing in a context where the xml:lang value is `en-US`, the following call returns “Fig.”, because it was defined as the text for the variable with id value of `Figure` in step 5, which overrides the default text found in **org.dita.base**. <xsl:call-template name="getVariable"> <xsl:with-param name="id" select="Figure"/> </xsl:call-template>
###### Adding new languages
*Extend the toolkit’s generated text capabilities by adding new language files.*
1. Copy this file to your plug-in.
  - non-PDF output: `plugins/org.dita.base/xsl/common/strings.xml`
  - PDF output: `plugins/org.dita.pdf2/cfg/common/vars/strings.xml`
2. In your plug-in, edit `strings.xml` to contain references to the language files for which you are providing custom strings. <?xml version="1.0" encoding="UTF-8"?> <!-- Provide new languages for Gaelic and Vietnamese. --> <langlist> <lang xml:lang="ga" filename="strings-ga-ga.xml"/> <lang xml:lang="ga-GA" filename="strings-ga-ga.xml"/> <lang xml:lang="vi" filename="strings-vi-vn.xml"/> <lang xml:lang="vi-VN" filename="strings-vi-vn.xml"/> </langlist>
3. Copy this file to your plug-in into the same directory as step 1.
  - non-PDF output: `plugins/org.dita.base/xsl/common/strings-en-us.xml`
  - PDF output: `plugins/org.dita.pdf2/cfg/common/vars/en.xml`
4. Rename the file to match the language you wish to add (for instance, `strings-vi-vn.xml`).
5. Without changing the id value, replace the generated text string for each variable. <variables> <variable id="Figure">Hình</variable> <variable id="Table">Bảng</variable> <variable id="Next topic">Chủ đề tiếp theo</variable> [...] <variable id="Copyright">Bản quyền</variable> <variable id="a11y.and-then"/> </variables>
6. Repeat step 3 to step 5 for each language.
7. Update your `plugin.xml` file to extend the strings available. <plugin id="com.example.your-plugin"> <feature extension="dita.xsl.strings" file="xsl/common/strings.xml"/> </plugin> Your custom language strings are available to your stylesheets. For example, if processing in a context where the xml:lang value is `vi-VN`, the following call returns “Chủ đề tiếp theo” because it was defined as the text for the variable with id value of `Next topic` in step 5. <xsl:call-template name="getVariable"> <xsl:with-param name="id" select="'Next topic'"/> </xsl:call-template>
#### Migrating customizations
*If you have XSL transformation overrides, plug-ins or other customizations written prior to DITA-OT 4.4, you may need to make changes to ensure your overrides work properly with the latest toolkit versions.*
In some cases, you may be able to remove old code that is no longer needed. In other cases, you may need to refactor your code to point to the modified extension points, templates or modes in recent toolkit versions.
When migrating customizations, identify the version of the toolkit you're currently using (base version) and the version of the toolkit you want to migrate to (target version). Then, review all of the migration changes described in *all* of the versions from the base through the target. For instance, if you're currently on 2.2 and want to move to 3.3, you should review all of the changes in 2.3 through 3.3. You may want to start at the oldest version and read forward so you can chronologically follow the changes, since it is possible that files or topics have had multiple changes.
> **[NOTE]** DITA-OT releases follow semantic versioning guidelines. Version numbers use the `major.minor.patch` syntax, where `major` versions may include incompatible API changes, `minor` versions add functionality in a backwards-compatible manner and `patch` versions are maintenance releases that include backwards-compatible bug fixes. Custom plug-ins developed for a previous `major` version may require changes to work correctly with recent toolkit versions. Most plug-ins should be compatible with subsequent `minor` and `patch` versions of the `major` release for which they were originally developed.
##### Migrating to release 4.4
*DITA-OT 4.4 includes support for additional features in the upcoming DITA 2.0 standard, including the keytext and linktitle elements, new class attributes for navtitle, and new chunking code.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 4.4 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 4.4 Release Notes.
###### Preview DITA 2.0 updates
In addition to the DITA 2.0 preview support provided in DITA-OT 3.5 – 4.3, this release includes updated processing for the latest draft versions of the DITA 2.0 grammar files from OASIS (as of January 25, 2026).
> **[TIP]** Consider updating your documents and/or customizations to take advantage of the new features and prepare for the transition to DITA 2.0.
Simple chunking cases in DITA 1.x maps can now be processed using the DITA 2.0 chunking module in compatibility mode. For example, a DITA 1.3 map with `chunk="to-content"` is now processed as if it used the DITA 2.0 `chunk="combine"` action. This refactoring improves reliability by leveraging the newer chunking code, which has fewer bugs than the legacy implementation. Note that this may change how splitting operations generate file names. #4600
The DITAVAL outputclass attribute has been renamed to add-outputclass to match the DITA 2.0 specification. Support for the old attribute name is retained for backwards compatibility, but a DOTA014W warning message is now generated when the deprecated outputclass attribute is used. #4635
DITA-OT now supports the DITA 2.0 keytext element and implements the updated DITA 2.0 rules for generating key variable text. #4644
DITA-OT now supports the DITA 2.0 linktitle element and recognizes both the DITA 1.3 and DITA 2.0 class attributes for navtitle. When using a DITA 2.0 root map, the preprocessed map will contain both linktext (for DITA 1.3 compatibility) and linktitle (for DITA 2.0) elements. Plug-ins that handle navtitle or linktext may need to be updated to handle these new elements. #4734
> **[NOTE]** Other new or revised features proposed for DITA 2.0 are not yet supported. Additional features will be implemented in future versions of DITA-OT as the specification evolves.
##### Migrating to release 4.3
*DITA-OT 4.3 includes new `init` and `validate` subcommands that can be used to set up projects from a template and check files for errors before publishing. You can now publish multiple formats on the command line at once, add raw DITA to Markdown files, and publish bookmaps with PDF themes.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 4.3 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 4.3 Release Notes.
###### Bookmap support in PDF themes
The PDF theme plug-in `com.elovirta.pdf` has been updated to version 0.8 for better bookmap support. #111 You can now style the following bookmap elements in a YAML or JSON theme without building a custom PDF plug-in: part chapter appendix index
Table of contents (ToC) styles have moved to the root `style` key. ToC styling has also been extended for better bookmap support, so you can now specify styles for each level with dedicated keys such as `style-toc-part`, `style-toc-chapter`, etc.
Parts and chapters now also support their own local contents listings, which you can enable by setting the corresponding layout key, for example `chapter-layout: MINITOC`. You can then define styling for each level via keys like `style-part-toc-chapter`, or `style-chapter-toc-1`.
A new `default` theme provides basic styling such as font settings, indentation, and title numbering for a range of commonly used elements. This theme is not intended for publishing as is, but can serve as a foundation for custom themes, and reduce the number of elements you need to style yourself. To use the default theme as the baseline for your own custom theme, add `extends: default` to your theme file. #112, #114
###### Legacy sample files removed
The legacy Ant samples and garage sample files have been removed from the `docsrc/samples` subfolder of the installation directory. If your workflow relies on these files, you can restore them to the original location with the new `init` subcommand: `dita` `init` samples `path/to/dita-ot-dir/docsrc/samples`
##### Migrating to release 4.2
*DITA-OT 4.2 uses map-first pre-processing for HTML5 output and includes a new local configuration file, better CLI messages with support for overrides, a new version of the Lightweight DITA plug-in with enhancements to Markdown processing, and updates for the latest DITA 2.0 draft standard.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 4.2 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 4.2 Release Notes.
###### Common CSS changes
DITA-OT 4.2 includes several changes to the cascading style sheets generated by the HTML5 plug-in.
- HTML5 processing for note elements now wraps the note body in a div element with the `note__body` class, allowing it to be styled separately from the note title. For backwards compatibility, the common CSS files have been updated to display the note body inline with the note title to avoid a new line break before the content division element. #3955
- The DITA standard defines a compact attribute for list elements. Previously, this attribute was published to XHTML and HTML5 as an HTML compact attribute. However, the compact attribute was deprecated in HTML4 (over 20 years ago). Now, DITA compact attributes are published to XHTML and HTML5 as class="compact" keywords. New rules with the class selectors have been added to the default CSS files. Rules with the legacy compact list attributes have been marked as deprecated with Sass warn rules and will be removed from a future version of DITA-OT. Any custom CSS rules referencing the compact attribute should be updated. #4298, #4303, #4358
- Legacy table presentation classes that were deprecated in DITA-OT 2.3 have now been removed from the common CSS files. #4364
  - `cellrowborder`
  - `row-nocellborder`
  - `cell-norowborder`
  - `nocellnorowborder`
  - `firstcol`
> **[ATTENTION]** In publishing environments that do not use the default CSS files — or those that include HTML generated by older versions of DITA-OT — these styles may need to be implemented in custom stylesheets.
###### Upgrade stylesheets to XSLT3
DITA-OT 4.2 updates XSLT stylesheet headers from XSLT version 1.0 and 2.0 to version 3.0 to make way for the use of XSLT3 features in future toolkit versions.
This is a backwards-compatible change, as there are no changes to the actual code; only the stylesheet headers have been modified for now. This approach has been chosen to help identify any external or third-party incompatibilities that might result from switching to XSLT3.
> **[ATTENTION]** The next major version of DITA-OT will upgrade template content to use XSLT3 syntax.
To ensure plug-ins remain compatible with future versions of DITA-OT and Saxon-HE, the DITA Open Toolkit project recommends upgrading all stylesheets to XSLT 3.0.
Change any occurrences of xsl:stylesheet version="1.0" or xsl:stylesheet version="2.0" in custom plug-in stylesheets to at least xsl:stylesheet version="3.0".
###### Map-first pre-processing
DITA-OT provides a map-first pre-processing option as an alternative to the default `preprocess` operation. The method, which was introduced in DITA-OT 2.5 as an experimental feature, has since been improved and is ready for use in production scenarios. Map-first pre-processing provides the same functionality as the default `preprocess`, but takes a different approach.
The internal extension points that run before or after individual steps in the original `preprocess` pipeline (`preprocess.*.pre/preprocess.*.post`) are not available in the newer map-first pre-processing pipeline (`preprocess2`), which is used in the PDF and HTML Help transformations as of DITA-OT 3.0, and in HTML5 and Normalized DITA output as of DITA-OT 4.2.
> **[TIP]** See Map-first pre-processing for information on how to use (or test) map-first pre-processing, or revert to the legacy `preprocess` target.
##### Migrating to release 4.1
*DITA-OT 4.1 includes a new version of the Lightweight DITA plug-in with significant enhancements to Markdown processing, and updates for the latest DITA 2.0 draft standard.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 4.1 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 4.1 Release Notes.
###### Legacy tt style attributes moved to CSS
The HTML5 plug-in has been updated to remove the remaining inline style attributes that prevented custom plug-ins from overriding the monospace font presentation of teletype tt elements.
These changes move the default teletype styling to CSS to allow users to override the presentation in custom stylesheets. The output is visually equivalent to the results generated by previous toolkit versions.
> **[IMPORTANT]** In publishing environments that do not use the default CSS files, these styles may need to be implemented in custom stylesheets.
##### Migrating to release 4.0
*DITA-OT 4.0 requires Java 17 and includes a new plug-in for easier PDF customization, project file improvements, updates to LwDITA processing, and support for the split chunking feature in the latest draft of the upcoming DITA 2.0 standard.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 4.0 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 4.0 Release Notes.
###### DITA-OT now requires Java 17
DITA-OT 4.4 is designed to run on Java version 17 or later and built and tested with the Open Java Development Kit (OpenJDK). Compatible Java distributions are available from multiple sources: You can download Oracle distributions from oracle.com/java under commercial license. Eclipse Temurin is the free OpenJDK distribution available from adoptium.net. Free OpenJDK distributions are also provided by Amazon Corretto, Azul Zulu, and Red Hat. Java versions are also available via package managers such as Chocolatey, Homebrew, or SDKMAN!
[NOTE] The Java virtual machine is generally backwards compatible, so class files built with earlier versions should still run correctly with Java 17 and DITA-OT 4.4. If your DITA-OT installation contains plug-ins with custom Java code, you may need to recompile these with Java 17 — but in most cases, this step should not be necessary.
###### Deprecated attribute set reflection in PDF2
The legacy attribute set reflection in PDF2 has been replaced with code that generates new attribute sets directly. This change is backwards-compatible as the old attribute set reflection code has been retained, but PDF2 now uses the new attribute set generation mechanism everywhere reflection was used. Custom plug-ins that still use reflection should be updated to the new approach, as the legacy code may be removed in a future version. #3827, #3829
###### Code references now default to UTF-8 encoding
The default character set for code references has been changed from the system default encoding to UTF-8.
This allows a wider range of characters to be used without needing to specify the format attribute on the coderef element as described in character set definition or change the default encoding in the `configuration.properties` file. #4046 [NOTE] If you have code references that require a different encoding, use either of these mechanisms to specify the character set explicitly.
###### Deprecated place-tbl-lbl template in HTML5
The `place-tbl-lbl` template that was originally used to define table titles in XHTML has been deprecated in HTML5 processing and will be removed in a future release. This template was carried over from XHTML code (which still has a copy that is used), but the copy in HTML5 is not called. #3435, #4056
###### Deprecated skip properties
Many Ant targets refer to `skip` properties that can be used to disable pre-processing steps. In earlier releases, these properties were not set or named consistently; they are now generated automatically with more consistent naming and behavior. #3845, #3851
As of DITA-OT 4.0, direct use of these internal properties is deprecated, and will stop the build with an error:
[DOTA015F] Internal property preprocess.copy-flag.skip may not be set directly. Use property build-step.copy-flag instead.
For example, if your custom plug-ins previously used `skip` properties to disable pre-processing steps, `<property name="preprocess.copy-image.skip" value="true"/>` `<property name="preprocess.copy-html.skip" value="true"/>` `<property name="preprocess.copy-flag.skip" value="true"/>` use the new Boolean `build-step` properties instead. `<property name="build-step.copy-image" value="false"/>` `<property name="build-step.copy-html" value="false"/>` `<property name="build-step.copy-flag" value="false"/>`
##### Migrating to release 3.7
*DITA-OT 3.7 includes stable IDs in re-used content, a common variable format for generated text strings, and an updated preview of features for the latest draft of the upcoming DITA 2.0 standard, such as the new “combine” chunk action, the titlealt element, and the alternative titles domain.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 3.7 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 3.7 Release Notes.
###### Common format for generated text
Prior to DITA-OT 3.7, there were two different XML structures for adding or modifying generated text (gentext). The base plug-in **org.dita.base** and any custom overrides defined via the `dita.strings.xsl` extension point used a root element strings, with individual strings in str elements with name attributes. This format was previously used for HTML, and all other output formats except PDF.
![Base strings file structure prior to DITA-OT 3.7](d10729e26019)
The PDF plug-in **org.dita.pdf2** used a root element vars with an XML namespace, and strings in variable elements with id attributes.
![PDF2 strings file structure prior to DITA-OT 3.7](d10729e26043)
Starting with DITA-OT 3.7, these structures have been deprecated and replaced with a new unified format. All files now use variables as the root element, with the variable elements previously used in PDF strings. The new format supports the XSL parameters used by the earlier PDF strings format to pass dynamic information such as chapter numbers or figure titles.
![New common variable format as of DITA-OT 3.7](d10729e26062)
The old formats are still supported, but plug-in developers should update any generated text files to reflect the new structure, as support for the old formats may be removed in a future release. #3817
###### CSS precedence
The order of elements in the head element of the HTML template files was changed to facilitate overrides. The common CSS stylesheets and any custom CSS files specified via `args.css` now come **after** the contents of the custom header file specified via `args.hdf`. This change better supports use cases in which the custom header file is used to insert references to external CSS stylesheets for frameworks like Bootstrap. In previous versions of DITA-OT, framework styles took precedence over any equivalent rules in the user’s custom stylesheet. This change allows rules in custom CSS files specified via `args.css` to override any of the framework styles as necessary.
###### Deprecated legacy gen-user templates
The legacy `gen-user` templates that were originally used to add content to the head element have been deprecated and will be removed in a future release. For each of these templates, parameter-based customizations are available that can be used to specify files that contain content that extends the default processing. #3835 `gen-user-head` → use `args.hdf` instead `gen-user-header` → use `args.hdr` `gen-user-footer` → use `args.ftr` `gen-user-scripts` → use `args.hdf` `gen-user-styles` → use `args.css`
###### Ancestor links
The mappull processing step has changed how related links are generated with `args.rellinks`. Starting in 3.7, noparent will not generate any ancestor links and nofamily will not generate sibling, cousin, ancestor, or descendant links.
Prior to 3.7, `args.rellinks`=all did not actually include all links. Now it will. As in previous versions, the default value for PDF output is nofamily, and other output formats include all link roles except `ancestor` links.
The default processing sets the internal Ant property `include.rellinks` to `#default parent child sibling friend next previous cousin descendant sample external other`.
###### ToC navigation role
Table of contents navigation in HTML5 output used a nav element with the ARIA role attribute set to `toc`. Certain accessibility tools flagged this as an error. The invalid role has been replaced with the `navigation` landmark role. A new `toc` class allows custom CSS styles to target the ToC navigation. CSS rules that use the `nav[role='toc']` selector can be simplified to `nav.toc`.
###### Common attributes mode
A `commonattributes` mode was added to the HTML5, PDF, and XHTML plug-ins to allow for easier extension. This is a backwards compatible change, however, existing plug-ins should be changed to use the new `commonattributes` mode. Named template prior to version 3.7 <xsl:template name="commonattributes"> <!-- whole copy of commonattributes named template with customizations --> </xsl:template> Template mode as of version 3.7 <xsl:template match="@* | node()" mode="commonattributes"> <xsl:param name="default-output-class" as="xs:string*"/> <xsl:next-match> <xsl:with-param name="default-output-class" select="$default-output-class"/> </xsl:next-match> <!-- customizations --> </xsl:template>
###### XSL modes
The HTML5 stylesheets were updated to use XSL modes instead of named templates.
This is a backwards compatible change, however, existing plug-ins should be changed to use modes instead of named templates for: `copyright` `gen-endnotes` `generateDefaultMeta` `generateCssLinks` `generateChapterTitle` `processHDF` `generateBreadcrumbs` `processHDR` `processFTR` `generateCharset`
##### Migrating to release 3.6
*DITA-OT 3.6 includes performance enhancements such as processing in parallel and in memory, support for PDF changebars with Apache FOP, and an updated preview of features for the latest draft of the upcoming DITA 2.0 standard, including the audio and video elements, and the new emphasis domain.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 3.6 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 3.6 Release Notes.
###### Parallel processing
Pre-processing module code can now be run in parallel by setting the `parallel` parameter to true. The performance benefits this option provides depend heavily on the source file set, the DITA features used in the project, and the computer doing the processing, but under the right circumstances, you may see notable improvements when this option is enabled.
###### In-memory processing
DITA-OT 3.6 introduces a new Store API with preview support for in-memory processing. The Cache Store can be activated by setting the `store-type` parameter to memory. In-memory processing provides performance advantages in I/O bound environments such as cloud computing platforms, where processing time depends primarily on how long it takes to read and write temporary files. For more information, see Store API – Processing in memory.
###### Caching DITA class instances
The DITA-OT Java code uses a new caching `DitaClass.getInstance(cls)` factory method rather than generating `DitaClass` instances directly. This allows previously created instances to be re-used, which reduces the number of instances that need to be created.
> **[IMPORTANT]** Custom plug-ins that use the `DitaClass` constructor in Java code should be updated to use the `getInstance` factory method instead.
###### PDF changebars with Apache FOP
For DITA-OT 3.4, the bundled Apache™ Formatting Objects Processor library was upgraded to version 2.4, which included support for changebars, but those features were not yet enabled in DITA-OT 3.4 pending further testing. DITA-OT 3.6 removes the FOP-specific overrides that disabled changebars in earlier versions, allowing the default PDF2 flagging routines to be applied when generating PDFs with FOP. For details, see Generating revision bars.
Plug-ins that implemented custom FOP flagging by overriding the `org.dita.pdf2.fop/xsl/fo/flagging_fop.xsl` stylesheet in prior versions will need to be updated, as this file is no longer available in DITA-OT 3.6. #3511, #3591
###### Dublin Core metadata removed from HTML5
Up to version 3.5, DITA-OT included the Dublin Core Metadata Element Set in both XHTML and HTML5 output. DITA-OT 3.6 no longer generates Dublin Core metadata in HTML5 output.
> **[TIP]** If necessary, the org.dita.html5.dublin-core plug-in can be installed from the plug-in registry at dita-ot.org/plugins to add Dublin Core metadata to HTML5.
To install the plug-in, run the following command:
```syntax-bash
dita install org.dita.html5.dublin-core
```
###### Legacy style attributes moved to CSS
Remaining inline style attributes were removed from HTML5 code, which prevented custom plug-ins from overriding the presentation of the corresponding elements, including: line-through and overline elements syntax diagrams long quote citations Boolean states
These changes move the default presentation rules to CSS to allow users to override these styles in custom stylesheets. The output is visually equivalent to the results generated by previous toolkit versions.
> **[IMPORTANT]** In publishing environments that do not use the default common CSS files, these styles may need to be implemented in custom stylesheets.
###### XSL variable msgprefix removed
The `msgprefix` variable (“DOTX”) has been deprecated since DITA-OT 2.3 and is now removed from DITA-OT 3.6. For more information, see Migrating to release 2.3.
##### Migrating to release 3.5
*DITA-OT 3.5 includes support for additional input resources, an alternative subcommand syntax for the `dita` command, and an initial preview of features for the latest draft of the upcoming DITA 2.0 standard.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 3.5 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 3.5 Release Notes.
###### New subcommands
The `dita` command line interface has been refactored to support subcommands for common operations.
> **[IMPORTANT]** The new subcommands supersede the deprecated X-Toolkit–style single-hyphen keyword variants (such as `-install`), and the corresponding GNU-style option keywords preceded by two hyphens (such as `--install`).
- **`dita install`**: Installs or reloads plug-ins (replaces `dita` `--install`)
- **`dita plugins`**: Prints a list of installed plug-ins (replaces `dita` `--plugins`)
- **`dita transtypes`**: Prints a list of installed transformation types, or *output formats* (replaces `dita` `--transtypes`)
- **`dita uninstall`**: Removes and deletes a plug-in (replaces `dita` `--uninstall`)
- **`dita version`**: Prints version information and exits (replaces `dita` `--version`)
> **[TIP]** The double-hyphen option syntax has been retained for backwards compatibility, so if you use commands like `dita` `--install` in scripts, they will still work, but you may want to migrate your scripts to the new subcommand syntax.
###### Legacy constructs removed
DITA-OT 3.5 no longer includes the following legacy properties, list files, and targets, which were deprecated in previous releases. These constructs were no longer used in recent releases, and have now been removed entirely.
The following Ant targets have been removed from the pre-processing pipeline:
- `mappull` and `mappull-check`, which were used to pull metadata (such as navtitle) into the map from referenced topics prior to DITA-OT 2.2 (merged with `move-meta-entries`)
- `conref-check`, deprecated since 2.3
- `coderef`, which was used to resolve code references in input files prior to 2.3 (merged with `topic-fragment`)
- `copy-subsidiary` and `copy-subsidiary-check`, which were used to copy files to the temporary directory prior to 2.1
Recent DITA-OT versions provide alternative mechanisms to achieve the same results, such as the ditafileset element to select resources in the temporary directory.
Along with the obsolete targets, the following Ant properties have been removed:
- `canditopicsfile`
- `canditopicslist`
- `conreffile`
- `conreflist`
- `conreftargetsfile`
- `conreftargetslist`
- `copytosourcefile`
- `copytosourcelist`
- `fullditamapandtopicfile`
- `fullditamapandtopiclist`
- `fullditamapfile`
- `fullditamaplist`
- `fullditatopicfile`
- `fullditatopiclist`
- `hrefditatopicfile`
- `hrefditatopiclist`
- `hreftargetsfile`
- `hreftargetslist`
- `htmlfile`
- `htmllist`
- `imagefile`
- `imagelist`
- `outditafilesfile`
- `outditafileslist`
- `resourceonlyfile`
- `resourceonlylist`
- `subjectschemefile`
- `subjectschemelist`
- `subtargetsfile`
- `subtargetslist`
- `user.input.file.listfile`
- `user.input.file`
The following obsolete list files are no longer generated in the temporary directory:
- `canditopics.list`
- `conref.list`
- `conreftargets.list`
- `copytosource.list`
- `fullditamap.list`
- `fullditamapandtopic.list`
- `fullditatopic.list`
- `hrefditatopic.list`
- `hreftargets.list`
- `html.list`
- `image.list`
- `outditafiles.list`
- `resourceonly.list`
- `subjectscheme.list`
- `subtargets.list`
- `user.input.file.list`
- `usr.input.file.list`
For example, if your plug-in previously used the `fullditatopicfile` to select resources in the temporary directory like this:
```xml normalize-space show-line-numbers show-whitespace
<xslt basedir="${dita.temp.dir}"
      destdir="${output.dir}"
      includesfile="${dita.temp.dir}${file.separator}${fullditatopicfile}"
      style="${args.xsl}">
  [...]
</xslt>
```
With DITA-OT 2.4 or newer, use the ditafileset element instead:
```xml normalize-space show-line-numbers show-whitespace
<xslt basedir="${dita.temp.dir}"
      destdir="${output.dir}"
      style="${args.xsl}">
  <ditafileset format="dita" processingRole="normal"/>
  [...]
</xslt>
```
If your plug-in previously used the `user.input.file.listfile` to process the start map like this:
```xml normalize-space show-line-numbers show-whitespace
<xslt [...]
      includesfile="${dita.temp.dir}${file.separator}${user.input.file.listfile}"/>
```
Use the ditafileset element as follows:
```xml normalize-space show-line-numbers show-whitespace
<xslt [...] >
  <ditafileset input="true" format="ditamap"/>
</xslt>
```
###### Adjusting output file names
Two new parameters can be used to dynamically adjust the names and locations of output files in transformations that use the map-first pre-processing routine (`preprocess2`).
These parameters can be passed on the command line, or included in a custom plug-in via property elements in an Ant script as described in Adjusting file names in map-first pre-processing. Use `result.rewrite-rule.class` to rewrite filenames with a Java class that implements the `org.dita.dost.module.RewriteRule` interface Use `result.rewrite-rule.xsl` to rewrite via an XSLT stylesheet
##### Migrating to release 3.4
*DITA-OT 3.4 includes an official Docker container image, a separate plug-in for PDF indexing, a new option to skip HTML5 cover pages, and initial support for project files that allow you to define multiple deliverables in advance, and publish them all at once.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 3.4 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 3.4 Release Notes.
###### New indexing plug-in
DITA-OT 3.4 extracts the PDF indexing code to a separate `org.dita.index` plug-in, and adds a new `depend.org.dita.pdf2.index` extension point that can be used to add custom index processing targets to PDF output.
The built-in index processing has been disabled and deprecated. If you have overridden index processing via the `transform.topic2fo` target in the past, you can set the new `org.dita.index.skip` property to yes and re-enable the `transform.topic2fo.index` target with feature extension="depend.org.dita.pdf2.index" value="transform.topic2fo.index"/ in your plug-in configuration.
**New plug-ins**
|Plug-in|Source code location|
|-|-|
|org.dita.index|org.dita.index|
###### Legacy plug-ins removed
DITA-OT 3.4 no longer includes the following legacy transformation plug-ins in the default distribution:
**Legacy plug-ins**
|Plug-in|Source code location|
|-|-|
|TocJS|com.sophos.tocjs|
|troff|org.dita.troff|
> **[NOTE]** If necessary, legacy plug-ins may be re-installed from earlier DITA-OT distributions, but they are no longer actively maintained or supported by the core toolkit committers. The source code is available on GitHub for anyone interested in maintaining the plug-ins for use with future toolkit versions.
To re-install the plug-in(s) from the plug-in registry at dita-ot.org/plugins, run the following command(s):
```syntax-bash
dita --install=com.sophos.tocjs
dita --install=org.dita.troff
```
##### Migrating to release 3.3
*DITA-OT 3.3 includes new attribute sets for HTML5 customization, support for custom integration processing, rotated table cells in PDF output, and hazard statements in HTML output.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 3.3 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 3.3 Release Notes.
###### Secure connections to the plug-in registry
> **[ATTENTION]** To ensure data integrity during the plug-in installation process, Transport Layer Security (TLS) will soon be required to access the plug-in registry. If you are using DITA-OT 3.3, 3.2, or 3.2.1 and are unable to upgrade to the latest version, modify the `registry` key in the `config/configuration.properties` file to switch the URI schema to `https://`, so the entry reads `https://plugins.dita-ot.org/`.
For more information, see Adding plug-ins via the registry.
###### Base plug-in files moved to plugins directory
Various XSLT files and other resources have been moved from the root of the DITA-OT installation directory to the base plug-in directory `plugins/org.dita.base`.
> **[ATTENTION]** There is no longer an `xsl/` directory in the installation root.
If your plug-ins use the `plugin` URI scheme as recommended in the Plug-in coding conventions, this change should not require any modifications to custom plug-in code:
In XSLT, use the `plugin` URI scheme in xsl:import and xsl:include to reference files in other plug-ins.
Instead of:
<xsl:import href="../../org.dita.base/xsl/common/output-message.xsl"/>
use:
<xsl:import href="plugin:org.dita.base:xsl/common/output-message.xsl"/>
As with the plug-in directory property in Ant, this allows plug-ins to resolve to the correct directory even when a plug-in moves to a new location. The plug-in is referenced using the syntax `plugin:plugin-id:path/within/plugin/file.xsl`.
###### Relocated catalog
Along with the other base plug-in files, the `catalog-dita.xml` file has been moved from the root of the DITA-OT installation directory to `plugins/org.dita.base`. External systems that rely on this catalog should be updated with the new location. Ant scripts and DITA-OT plug-ins should use the plug-in directory property to refer to the file as `${dita.plugin.org.dita.base.dir}/catalog-dita.xml`. A placeholder with a nextCatalog entry is provided in the original location for backwards compatibility, but this file may be removed in an upcoming release.
![Legacy catalog placeholder content](d10729e27560)
###### Deprecated properties
The `templates` key in configuration properties has been deprecated in favor of the template element in `plugin.xml`.
###### New attribute sets for HTML5 customization
A series of new attribute sets has been added to the default HTML5 transformation to facilitate customization with additional ARIA roles, attributes, or CSS classes. Attribute sets are provided for: `article` `banner` `footer` `main` `navigation` `toc` If you have previously copied XSL templates (or template modes) to custom plug-ins only to add classes required by web frameworks such as Bootstrap or Foundation (or your company CSS), you may be able to simplify your customizations by using the new attribute sets instead of overriding the default templates.
##### Migrating to release 3.2
*DITA-OT 3.2 includes new command-line options, support for RELAX NG parsing and validation, preliminary processing for the XDITA authoring format proposed for Lightweight DITA, and a plug-in registry that makes it easier to discover and install new plug-ins.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 3.2 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 3.2 Release Notes.
###### Deprecated targets
The `configuration-jar` Ant target used during the plug-in integration process has been deprecated and may be removed in an upcoming release. This was previously used to package additional configuration files and properties into `lib/dost-configuration.jar`, but recent versions of DITA-OT include the `config` directory in the classpath for this purpose, so the configuration JAR is no longer necessary.
###### Secure connections to the plug-in registry
> **[ATTENTION]** To ensure data integrity during the plug-in installation process, Transport Layer Security (TLS) will soon be required to access the plug-in registry. If you are using DITA-OT 3.2 or 3.2.1 and are unable to upgrade to the latest version, modify the `registry` key in the `config/configuration.properties` file to switch the URI schema to `https://`, so the entry reads `https://plugins.dita-ot.org/`.
For more information, see Adding plug-ins via the registry.
##### Migrating to release 3.1
*DITA-OT 3.1 includes support for DITA 1.3 SVG domain elements, enhanced codeblock processing, and incremental improvements to Lightweight DITA processing and PDF output.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 3.1 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 3.1 Release Notes.
###### Custom if/unless attributes in Ant scripts
Ant scripts for DITA-OT builds now make use of if:set and unless:set attributes in the Ant namespace, which can be used to control whether parameters are passed to XSLT modules. These attributes replace custom implementations of `if` and `unless` logic introduced before Ant had this capability.
If your plug-ins include Ant scripts that use if or unless on param elements that pass XSLT parameters, add the following namespace attributes to the root project: xmlns:if=`"ant:if"` xmlns:unless=`"ant:unless"`
In custom Ant build files and in any files that supply parameters to existing DITA-OT XSLT modules, replace all occurrences of `if="property"` on param elements with `if:set="property"` (and `unless` → `unless:set` respectively).
<root xmlns:if="ant:if" xmlns:unless="ant:unless"> <param name="antProperty" expression="${antProperty}" if**:set**="antProperty"/> </root>
For more information on passing parameters to existing XSLT steps, see XSLT-parameter extension points.
###### Deprecated properties
As of DITA-OT 3.1, the Java class path is managed automatically, meaning you do not (and should not) use explicit references to Java class paths in your build scripts. In particular, the old `dost.class.path` property has been deprecated and should not be used. If you are migrating older plug-ins that manage their class path directly, you should remove any explicit class path configuration. If your plug-in was not already using the `dita.conductor.lib.import` extension point to integrate its JAR dependencies you must add it.
The effective DITA-OT class path is the combination of the JAR files in the main `lib/` directory and the plug-in-contributed JARs, which are listed in `config/env.sh`. The `env.sh` file is updated automatically when plug-ins are installed or removed.
The `xml.catalog.files` property has been deprecated and should not be used. Replace any such references with the `xml.catalog.path` instead.
###### PDF – Enabling line numbers in codeblocks
The `codeblock.generate-line-number` template mode default has been changed to check for the `show-line-numbers` keyword in the outputclass attribute. Earlier versions of DITA-OT required custom PDF plug-ins to override the template mode to return `true()`.
##### Migrating to release 3.0
*DITA-OT 3.0 adds support for Markdown, normalized DITA output, and the alternative authoring formats proposed for Lightweight DITA. The map-first pre-processing approach provides a modern alternative to the default `preprocess` operation.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 3.0 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 3.0 Release Notes.
###### Upgrade stylesheets to XSLT 2.0
The Saxon project has announced plans to remove XSLT 1.0 support from the Saxon-HE library that ships with DITA-OT:
DITA-OT 3.0 and 3.0.1 included Saxon-HE 9.8.0.5, which rejects XSLT stylesheets that specify `version="1.0"`. Plug-ins with XSLT templates specifying version 1.0 will fail with the message “XSLT 1.0 compatibility mode is not available in this configuration.”
To resolve this issue, change any occurrences of `<xsl:stylesheet version="1.0">` in custom plug-in stylesheets to at least `<xsl:stylesheet version="2.0">`.
> **[TIP]** DITA-OT 3.0.2 includes Saxon-HE 9.8.0.7, which restores XSLT 1.0 backwards-compatibility mode, but the DITA Open Toolkit project recommends upgrading all stylesheets to XSLT 2.0 to ensure plug-ins remain compatible with future versions of DITA-OT and Saxon-HE.
###### Legacy plug-ins removed
DITA-OT 3.0 no longer includes the following legacy transformation plug-ins in the default distribution:
**Legacy plug-ins**
|Plug-in|Source code location|
|-|-|
|JavaHelp|org.dita.javahelp|
> **[NOTE]** If necessary, legacy plug-ins may be re-installed from earlier DITA-OT distributions, but they are no longer actively maintained or supported by the core toolkit committers. The source code is available on GitHub for anyone interested in maintaining the plug-ins for use with future toolkit versions.
To re-install the JavaHelp plug-in, run the following command:
```
dita --install=https://github.com/dita-ot/org.dita.javahelp/archive/2.5.zip
```
###### Map-first pre-processing
DITA-OT provides a map-first pre-processing option as an alternative to the default `preprocess` operation. The method, which was introduced in DITA-OT 2.5 as an experimental feature, has since been improved and is ready for use in production scenarios. Map-first pre-processing provides the same functionality as the default `preprocess`, but takes a different approach.
The internal extension points that run before or after individual steps in the original `preprocess` pipeline (`preprocess.*.pre/preprocess.*.post`) are not available in the newer map-first pre-processing pipeline (`preprocess2`), which is used in the PDF and HTML Help transformations as of DITA-OT 3.0, and in HTML5 and Normalized DITA output as of DITA-OT 4.2.
> **[TIP]** See Map-first pre-processing for information on how to use (or test) map-first pre-processing, or revert to the legacy `preprocess` target.
###### New ant.import extension point
A new extension point has been added to make it easier to add new targets to the Ant processing pipeline.
Earlier versions of DITA-OT use the `dita.conductor.target.relative` to call a wrapper file with a dummy task that imports the Ant project file. This approach is still supported for backwards compatibility, but the simpler `ant.import` approach should be used for all new customizations.
> **[TIP]** See Adding a new target to the Ant build process for details.
##### Migrating to release 2.5
*In DITA-OT 2.5, several frequently-overridden legacy style settings were removed from the default PDF plug-in. A separate plug-in can be used to restore the original settings.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 2.5 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 2.5 Release Notes.
###### Deprecated logging parameters
The `args.debug` and `args.logdir` properties have been deprecated and will be removed in an upcoming version of DITA-OT.
- To enable debug logging, use `dita` `--debug`. [ATTENTION] Debug logging requires additional resources and can slow down the build process, so it should only be enabled when further details are required to diagnose problems.
- To write the log to a file, use `dita` `--logfile`=`file` or `ant` `-l` `file` and specify the path to the log file. Unless an absolute path is specified, the value will be interpreted relative to the current directory.
###### Default PDF style improvements
Several legacy styles have been modified or removed in the default PDF plug-in `org.dita.pdf2`, including the following:
In task topics with only a single step, the step is now rendered as a simple block (rather than as a list item without a label). Table containers now inherit the initial indentation (`start-indent`) from the parent elements. Borders and indentation have been removed from example elements. Links are no longer italicized. Titles for related link lists have been standardized to use the `common.title` attribute set (which applies the `sans-serif` font-family) and bold font weight. Several remaining occurrences of left/right borders, margins, padding, and text alignment now use the corresponding start/end equivalents to better support right-to-left languages.
###### External plug-in for legacy PDF styling
If you have a custom PDF plug-in that explicitly depends on the previous default settings for the aforementioned styles, the `org.dita.pdf2.legacy` plug-in can be used to restore the pre–2.5 styles.
|Plug-in|Source code location|
|-|-|
|`org.dita.pdf2.legacy`|org.dita.pdf2.legacy|
To install the legacy PDF plug-in, run the following command:
```
dita --install=https://github.com/dita-ot/org.dita.pdf2.legacy/archive/2.5.zip
```
> **[ATTENTION]** Only install the legacy PDF plug-in if you have a custom PDF plug-in that requires the pre–2.5 styles. If your plug-in was designed for DITA-OT 2.4 and does not override these settings, there is no need to install the legacy PDF plug-in.
##### Migrating to release 2.4
*In DITA-OT 2.4, the HTML5 transformation was refactored as an independent plug-in that no longer depends on the XHTML plug-in.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 2.4 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 2.4 Release Notes.
###### HTML5
- The HTML5 transformation introduced in release 2.0 as part of the XHTML plug-in was moved to a separate HTML5 plug-in in release 2.2, but that version of the HTML5 transformation still depended on the XHTML plug-in for certain common processing. In release 2.4, all dependencies between HTML5 and XHTML have been removed to ensure that HTML5 processing can be further refactored in the future without affecting XHTML output, or other HTML-based transformations such as eclipsehelp, htmlhelp or javahelp. Customizations that extended the previous HTML5 output under the XHTML plug-in (as provided in releases 2.0 and 2.1) or the HTML5 plug-in that shipped with release 2.2 will need to be refactored to build on the new HTML5 plug-in.
- Note title processing was revised in release 2.2 to include a common `note__title` class for note elements of all types. The legacy `{$type}title` classes (such as `.notetitle`, `.cautiontitle`, `.tiptitle`, etc.) were included in release 2.2 for backwards compatibility, but have now been removed in release 2.4. Stylesheets that apply formatting overrides to note titles should be revised to replace the deprecated class selectors with the equivalent descendant selectors, for example:
  - `.note_note .note__title`
  - `.note_caution .note__title`
  - `.note_tip .note__title`
###### Legacy plug-ins removed
DITA-OT 2.4 no longer includes the following legacy transformation plug-ins in the default distribution:
**Legacy plug-ins**
|Plug-in|Source code location|
|-|-|
|DocBook|org.dita.docbook|
|Eclipse Content|org.dita.eclipsecontent|
|OpenDocument Text|org.dita.odt|
|Word RTF|org.dita.wordrtf|
> **[NOTE]** If necessary, legacy plug-ins may be re-installed from earlier DITA-OT distributions, but they are no longer actively maintained or supported by the core toolkit committers. The source code is available on GitHub for anyone interested in maintaining the plug-ins for use with future toolkit versions.
##### Migrating to release 2.3
*In DITA-OT 2.3, HTML5 table processing has been refactored to use HTML5 best practices and improved CSS properties. In PDF output, table heads and key columns no longer include shading, and unused localization variables have been deprecated. The template for generated error messages has been updated to use a single `id` variable that contains the entire message ID.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 2.3 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 2.3 Release Notes.
###### HTML5
The HTML5 table processing has been refactored to use valid HTML5 markup, HTML5 best practices, and better CSS properties for styling. BEM-style CSS classes are now generated with the name of the containing element, the name of the attribute, and the value of the attribute.
Common CSS files are now generated using separate modules for each DITA domain, implemented as Sass partials to better support extensions with CSS frameworks, custom plug-ins and future toolkit versions.
###### HTML-based formats
The XSLT `tm-area` named template, which used to toggle rendering of trademark symbols in US English and Asian languages (Japanese, Korean, and both Chinese) but ignore them in all other languages, has been deprecated. Trademark symbols are now rendered uniformly for all languages and the template will be removed in an upcoming release.
In previous releases, short descriptions in abstract elements were rendered as division elements (div), rather than paragraphs (p). Processing has been revised to ensure that short descriptions are consistently rendered as paragraphs, regardless of whether they appear in abstract elements. Users who have previously implemented custom CSS rules to style `div.shortdesc` like paragraphs should be able to remove these rules.
###### PDF
The `antiquewhite` background color has been removed from table heads and key column contents in simpletable and properties tables to synchronize presentation with choicetable and provide a more uniform customization baseline between PDF output and HTML-based formats.
PDF: The I18N Java and XSLT processing code has been merged into single task. This eliminated the need for a `stage3.fo` file in the temporary directory; instead, `topic.fo` is generated directly from `stage2.fo`. If custom plug-ins were implemented to handle `stage3.fo`, they would need to be updated.
Localization variables that are no longer used in PDF processing have been deprecated and will be removed in an upcoming release. PDF customization plug-ins that make use of these variables should plan to refactor accordingly: Back button title Contents button title Forward button title Index button title Index multiple entries separator Main page button title Next page button title Online help prefix Online Help Search Method And Online Help Search Method Field Online Help Search Method Or Previous page button title Search button title Search Case Sensitive Switch Search Excluded Stop Words Message Search Highlight Switch Search index button title Search index field title Search index next button title Search Search Give No Results Message Search Search in Progress Message Search Stopped Message Search text button title Search text field title Search title Search Whole Words Switch Untitled section
> **[NOTE]** Most of these variables were never used by the PDF process, and most were not supported (or localized) for any language other than English.
###### Deprecated properties and targets
The following Ant properties have been deprecated: `conreffile`
The following pre-processing targets have been deprecated: `conref-check` `coderef`
###### Pre-processing
The order of the `chunk` and `move-meta-entries` pre-processing stages has been switched so that `chunk` comes first. This ensures that metadata is properly pulled or pushed into the chunked version of DITA topics.
###### Generating error messages
Previously, the XSLT `output-message` named template for generating error messages combined a global `msgprefix` variable and two parameters to determine the actual message ID. This function has been updated to use a single `id` variable that contains the entire message ID.
Plug-ins that make use of the `output-message` function should be updated to use the single `id` variable, as in:<xsl:call-template name="output-message"> <xsl:with-param name="id" select="'FULLMESSAGENUMBER'"/> <xsl:with-param name="msgparams">optional-message-parameters</xsl:with-param> </xsl:call-template>
The `msgprefix` XSL variable (“DOTX”) has been deprecated and will be removed in an upcoming release.
##### Migrating to release 2.2
*In DITA-OT 2.2, the HTML5 transformation was refactored as its own plug-in and separate plug-ins were created for each of the rendering engine-specific PDF transformations.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 2.2 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 2.2 Release Notes.
###### HTML5
The HTML5 transformation introduced in release 2.0 as part of the XHTML plug-in has been moved to a separate HTML5 plug-in. Customizations that extended the previous HTML5 output under the XHTML plug-in will probably need to be refactored on the new HTML5 plug-in.
Note title processing has been revised to use a common `note__title` class for note elements of all types. The legacy `{$type}title` classes (such as `.notetitle`, `.cautiontitle`, `.tiptitle`, etc.) are included for backwards compatibility, but are deprecated and will be removed in an upcoming release. Stylesheets that apply formatting overrides to note titles should be revised to replace the deprecated class selectors with the equivalent descendant selectors, for example `.note_note .note__title`, `.note_caution .note__title`, `.note_tip .note__title`, etc.
###### PDF
Processing specific to Apache FOP, Antenna House Formatter, and RenderX XEP has been separated into separate plug-ins for each of those rendering engines. Customizations that extended this processing might need to extend the new `org.dita.pdf2.fop`, `org.dita.pdf2.axf`, or `org.dita.pdf2.xep` plug-ins.
PDF customizations that are not specific to a rendering engine can continue to extend the `org.dita.pdf2` plug-in as before.
The default format for page numbers in the table of contents (toc) was switched to roman to align with preface and ensure consistent numbering styles for all frontmatter components in bookmap. This prevents numbering from switching back and forth between styles in bookmaps where the Preface follows the table of contents. Earlier versions of DITA-OT produced numbering sequences like `1,2,3,4,v,vi,7,8` in this use case.
###### Deprecated properties
The following Ant properties have been deprecated: `user.input.file`, use `user.input.file.uri` instead to specify the input file system path `user.input.dir`, use `user.input.dir.uri` instead to specify the input directory system path `InputMapDir`, use `InputMapDir.uri` instead to specify the input map directory system path
##### Migrating to release 2.1
*In DITA-OT 2.1, the `insertVariable` template was deprecated for PDF transformations and should be replaced with the `getVariable` template. Various `dita.out.map.*` targets have been deprecated in favor of updated `dita.map.*` equivalents.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 2.1 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 2.1 Release Notes.
The customFileUtils code used to handle input and output in earlier versions of DITA-OT has been replaced with the Apache Commons IO utilities library.
###### Deprecated targets
The following build targets have been deprecated and will be removed in an upcoming release:
- The `help` target that includes a reference to the current DITA-OT version during the build process.
###### Pre-processing
The following Ant properties and generated list files have been deprecated:
- `imagefile` property and `image.list` file
- `htmlfile` property and `html.list` file
The following pre-processing targets and extension points have been deprecated:
- The `copy-subsidiary` target used to copy subsidiary files
- The `copy-subsidiary-check` target used to check for subsidiary files
- The `depend.preprocess.copy-subsidiary.pre` extension point used to insert an Ant target before the `copy-subsidiary` step in the pre-processing stage.
A newdita.parser extension point has been added to allow plug-ins to contribute a custom parser for DITA files. If a custom DITA parser is defined, the pre-processing routines will use it during the gen-list and debug-filter stages to output DITA XML.
###### PDF
The following template has been deprecated:
- `insertVariable`, use `getVariable` instead
Calls to that template will result in warnings in the build log.
To update your plug-in, make the following changes:
```xml normalize-space show-line-numbers show-whitespace
<xsl:call-template name="insertVariablegetVariable">
  <xsl:with-param name="theVariableIDid" select="var-id"/>
  <xsl:with-param name="theParametersparams">
    params
  </xsl:with-param>
</xsl:call-template>
```
###### HTML-based output formats
The `keydefs` variable and the following XSL parameters have been deprecated: `KEYREF-FILE` `displaytext` `keys` `target`
The following template modes have been deprecated: `pull-in-title` `common-processing-phrase-within-link`
###### XHTML
The `dita.out.map.xhtml.toc` target has been deprecated and should be replaced with the updated `dita.map.xhtml.toc` equivalent.
Keydef processing has been removed from the XHTML rendering code. Keys are now resolved in one pre-processing step, whereas in earlier versions of DITA-OT, the XHTML code returned to the `keydef.xml` file to look up targets for phrase elements and pull in text when needed.
This change affects non-linking elements that can’t take href attributes, such as ph, keyword, cite, dt, term, and indexterm (when `$INDEXSHOW` is active).
###### HTMLHelp
The `dita.out.map.htmlhelp.*` targets have been deprecated and should be replaced with the updated `dita.map.htmlhelp.*` equivalents:
- `dita.out.map.htmlhelp.hhp`, use `dita.map.htmlhelp.hhp` instead
- `dita.out.map.htmlhelp.hhc`, use `dita.map.htmlhelp.hhc` instead
- `dita.out.map.htmlhelp.hhk`, use `dita.map.htmlhelp.hhk` instead
###### JavaHelp
The `dita.out.map.javahelp.*` targets have been deprecated and should be replaced with the updated `dita.map.javahelp.*` equivalents:
- `dita.out.map.javahelp.toc`, use `dita.map.javahelp.toc` instead
- `dita.out.map.javahelp.map`, use `dita.map.javahelp.map` instead
- `dita.out.map.javahelp.set`, use `dita.map.javahelp.set` instead
- `dita.out.map.javahelp.index`, use `dita.map.javahelp.index` instead
###### OpenDocument Text
Support for the `args.odt.img.embed` parameter has been removed from OpenDocument Text transformations. The previous default behavior was to embed images as Base64-encoded text, but editors do not use this as a default. Instead, office packages such as LibreOffice will convert embedded images into linked images on opening and saving an ODT file.
##### Migrating to release 2.0
*In DITA-OT 2.0, XSLT templates were converted to XSLT 2.0, variable typing was implemented, and some older templates were refactored or removed. In addition, the `dita` command simplifies distribution of plugins by allowing installation from a URL.*
> **[NOTE]** This topic provides a summary of changes in DITA-OT 2.0 that may require modifications to custom stylesheets or plug-ins. For more information on changes in this release, see the DITA-OT 2.0 Release Notes.
###### All transformations — variable typing
XSLT stylesheets were converted to XSLT 2.0. With that change, variable types were also implemented. Plug-ins that change template variable values will need to make the following changes:
- Declare the same types defined in the default templates with as.
- Ensure that the generated values conform to the declared type.
For example:
```xml
<xsl:variable name="urltest">
<xsl:variable name="urltest" as="xs:boolean">
```
###### All transformations — refactoring
Much of the toolkit code was refactored for release 2.0. Customization changes that were based on a specific template in a previous version of the toolkit might not work because the modified template is no longer used. If this is the case, the changes will need to be reimplemented based on the new XSLT templates.
###### HTML5
A new HTML5 transformation type has been added. Customizations that previously modified the XHTML output to generate valid HTML5 should still work, but basing your customization on the new transformation type might simplify the customization and reduce the work required to maintain compatibility with future versions of the toolkit.
> **[NOTE]** The HTML5 transformation was refactored with release 2.2. Before basing your customization on the changes in release 2.0, consider whether you might want to move to release 2.2 instead. See Migrating to release 2.2.
###### Plug-in installation and distribution
Plug-ins can now be installed or uninstalled from a ZIP archive using the new `dita` command. Plug-ins can also be installed from a referenced URL. See Arguments and options for the dita command.
##### Migrating to release 1.8
*In DITA-OT 1.8, certain stylesheets were moved to plug-in specific folders and various deprecated Ant properties, XSLT stylesheets, parameters and modes were removed from the XHTML, PDF and ODT transformations.*
Stylesheets for the following transformation types have moved to plug-in specific folders:
- eclipsehelp
- htmlhelp
- javahelp
- odt
- xhtml
###### Pre-processing
The following deprecated Ant properties have been removed:
- `dita.script.dir`, use `${dita.plugin.id.dir}` instead
- `dita.resource.dir`, use `${dita.plugin.org.dita.base.dir}/resource` instead
- `dita.empty`
- `args.message.file`
###### XHTML
XSLT Java extension `ImgUtils` has been removed from stylesheets and been replaced with pre-processing module `ImageMetadataModule`. The old `ImgUtils` Java classes are still included in the build.
###### PDF
The following deprecated XSLT stylesheets have been removed:
- `artwork-preprocessor.xsl`
- `otdita2fo_frontend.xsl`
The following deprecated XSLT templates have been removed:
- `insertVariable.old`
The following deprecated XSLT modes have been removed:
- `layout-masters-processing`
- `toc-prefix-text`, use `tocPrefix` mode instead
- `toc-topic-text`, use `tocText` mode instead
Link generation has been simplified by removing deprecated arguments in favor of `args.rellinks`. The following deprecated Ant properties have been removed:
- `args.fo.include.rellinks`
The following XSLT parameters have been removed:
- `antArgsIncludeRelatedLinks`
- `disableRelatedLinks`
A call to a named template `pullPrologIndexTerms.end-range` has been added to `processTopic*` templates to handle topic wide index ranges.
###### Legacy PDF
The following deprecated XSLT stylesheets have been removed:
- `dita2fo-shell_template.xsl`
- `topic2fo-shell.xsl`
###### ODT
Link generation has been simplified by removing deprecated arguments in favor of `args.rellinks`. The following deprecated Ant properties have been removed:
- `args.odt.include.rellinks`
The following XSLT parameters have been added:
- `include.rellinks`
The following XSLT parameters have been removed:
- `disableRelatedLinks`
##### Migrating to release 1.7
*In DITA-OT 1.7, a new pre-processing step implements flagging for HTML-based output formats. PDF processing was corrected with regard to `shortdesc` handling, and a new XSLT template mode was introduced for HTML TOC processing. Several stylesheets were moved to plug-in specific folders and deprecated properties and XSLT variables were removed.*
A new job status file `.job.xml` has been introduced and replaces `dita.list` and `dita.xml.properties` as the normative source for job status. If you have custom processing which modifies the job properties, you should change your code to modify `.job.xml` instead.
Support for the following deprecated properties has been removed:
- `dita.input`
- `dita.input.dirname`
- `dita.extname`
Stylesheets for the following transformation types have moved to plug-in specific folders:
- docbook
- eclipsecontent
- troff
- wordrtf
If custom plug-ins have hard coded paths to these stylesheets, update references to use either `plugin` URIs in `xsl:import` instructions or use `dita.plugin.*` Ant properties.
The integration process has been changed to use strict mode by default. For old plug-ins which are not valid, lax processing mode can still be used.
Plug-ins that use the `MessageUtils` Java class must use `getInstance` method to access the `MessageUtils` instance, as `getMessage` methods have been changed to instance methods.
###### Pre-processing
The pre-processing Ant dependency chain has been cleaned up. Tasks no longer depend on the previous task in the default chain, but rather the whole preprocess dependency chain is defined by the `preprocess` task.
###### HTML
Core TOC generation has been moved to a separate XSLT stylesheet `xsl/map2htmtoc/map2htmlImpl.xsl` and the new templates use the mode `toc`. Plug-ins which override HTML TOC processing should change the map processing templates to `toc` mode.
###### HTML and extended transformation types
Flagging logic has been pulled out of the core X/HTML code and moved to a preprocess step. This significantly simplifies and optimizes the X/HTML code, while making flagging logic available to any other transformation type. The new preprocess step implements all flagging logic; for each active flag, it adds a DITA-OT specific hint into the intermediate topics (implemented as a specialization of the DITA <foreign> element). As part of this change, all flagging-related templates in the XHTML code (such as start-flagit and gen-style) are deprecated.
If you override the X/HTML transforms, you may need to update your overrides to use the new flagging logic. In most cases this just means deleting calls to the deprecated templates; in some cases, the calls can be replaced with 2 lines to process flags in new places. You should compare your override to the updated XHTML code and update as needed. See XHTML migration for flagging updates in DITA-OT 1.7 for details.
Plug-ins that provide support for new transforms need to ensure that they properly support the DITA <foreign> element, which should be ignored by default; if so, this change will have no immediate impact. Support for flagging new transformation types may be more easily added based on this update, because there is no need to re-implement flagging logic, but this is not required. See Flagging (flag-module) for details on how to add flagging support.
###### PDF
The following deprecated XSLT variables have been removed:
- `page-margin-left`
- `page-margin-right`
XSLT stylesheets have been split to separate specialization topic code and new `xsl:import` instructions have been added to `topic2fo.xsl`. Plug-ins which define their own shell stylesheet should be revised to import all the required stylesheet modules.
PDF processing used to replace topic `shortdesc` with map `shortdesc`, but this behavior was incorrect and was removed to comply with the DITA specification.
A new `#note-separator` variable string was added to facilitate customization.
###### XHTML migration for flagging updates in DITA-OT 1.7
*This topic is primarily of interest to developers with XHTML transform overrides written prior to DITA-OT 1.7. Due to significant changes in the flagging process with the 1.7 release, some changes may be needed to make overrides work properly with DITAVAL-based flagging. The new design is significantly simpler than the old design; in many cases, migration will consist of deleting old code that is no longer needed.*
###### Which XHTML overrides need to migrate?
If your override does not contain any code related to DITAVAL flagging, then there is nothing to migrate.
If your builds do not make use of DITAVAL-based flagging, but call the deprecated flagging templates, then you should override but there is little urgency. You will not see any difference in the output, but those templates will be removed in a future release.
If you do make use of DITAVAL-based flagging, try using your override with 1.7. Check the elements you override: In some cases flags may be doubled. This will be the case if you call routines such as `start-flagit`. In some cases flags may be removed. This will be the case if you call shortcut routines such as `revtext` or `revblock`. In other cases, flags may still appear properly, in which case migration is less urgent.
For any override that needs migration, please see the instructions that follow.
###### Deprecated templates in DITA-OT 1.7
All of the old DITAVAL-based templates are deprecated in DITA-OT 1.7. If your overrides include any of the following templates, they should be migrated for the new release; in many cases the templates below will not have any effect on your output, but all instances should be migrated.
- The `gen-style` template used to add CSS styling
- The `start-flagit` and `end-flagit` templates used to generate image flags based on property attributes like audience
- The `start-revflag` and `end-revflag` templates, used to generate images for active revisions
- Shortcut templates that group these templates into a single call, such as:
  - `start-flags-and-rev` and `end-flags-and-rev`, used to combine flags and revisions into one call
  - `revblock` and `revtext`, both used to output start revisions, element content, and end revisions
  - The modes `outputContentsWithFlags` and `outputContentsWithFlagsAndStyle`, both used to combine processing for property/revision flags with content processing
- All other templates that make use of the `$flagrules` variable, which is no longer used in any of the DITA-OT 1.7 code
- All templates within `flag.xsl` that were called from the templates listed above
- Element processing handled with mode="elementname-fmt", such as `mode="ul-fmt"` for processing unordered lists and `mode="section-fmt"` for sections.
###### What replaces the templates?
The new flagging design described in the preprocess design section now adds literal copies of relevant DITAVAL elements, along with CSS-based flagging information, into the relevant section of the topic. This allows most flags to be processed in document order; in addition, there is never a need to read the DITAVAL, interpret CSS, or evaluate flagging logic. The `htmlflag.xsl` file contains a few rules to match and process the start/end flags; in most cases, all code to explicitly process flags can be deleted.
For example, the common logic for most element rules before DITA-OT 1.7 could be boiled down to the following: Match element Create `flagrules` variable by reading DITAVAL for active flags Output start tag such as div or span Call `commonattributes` and ID processing Call `gen-style` with `$flagrules`, to create DITAVAL-based CSS Call `start-flagit` with `$flagrules`, to create start flag images Call `start-revflag` with `$flagrules`, to create start revision images Output contents Call `end-revflag` with `$flagrules`, to create end revision images Call `end-flagit` with `$flagrules`, to create end flag images Output end tag such as /div or /span
In DITA-OT 1.7, style and images are typically handled with XSLT fallthrough processing. This removes virtually all special flag coding from element rules, because flags are already part of the document and processed in document order.
The sample above is reduced to: Match element Output start tag such as div or span Call `commonattributes` and ID processing Output contents Output end tag such as /div or /span
###### Migrating gen-style named template
Calls to the `gen-style` template should be deleted. There is no need to replace this call for most elements.
The `gen-style` template was designed to read a DITAVAL file, find active style-based flagging (such as colored or bold text), and add it to the generated style attribute in HTML.
With DITA-OT 1.7, the style is calculated in the pre-process flagging module. The result is created as outputclass on a ditaval-startprop sub-element. The `commonattributes` template now includes a line to process that value; the result is that for every element that calls `commonattributes`, DITAVAL style will be processed when needed. Because virtually every element includes a call to this common template, there is little chance that your override needs to explicitly process the style. The new line in `commonattributes` that handles the style is: <xsl:apply-templates select="*[contains(@class,' ditaot-d/ditaval-startprop ')]/@outputclass" mode="add-ditaval-style"/>
###### Migrating start-flagit, start-revflag, end-flagit, and end-flagit named templates
Calls to these templates fall into two general groups.
If the flow of your element rule is to create a start tag like div, `start-flagit`/`start-revflag`, process contents, `end-revflag`/`end-flagit`, end tag — you just need to delete the calls to these templates. Flags will be generated simply by processing the element contents in document order.
If the flow of your element rule processes flags outside of the normal document-order. There are generally two reasons this is done. The first case is for elements like ol, where flags must appear before the ol in order to create valid XHTML. The second is for elements like section, where start flags are created, followed by the title or some generated text, element contents, and finally end flags. In either of these cases, support for processing flags in document order is disabled, so they must be explicitly processed out-of-line.
This is done with the following two lines (one for start flag/revision, one for end flag/revision):
- Create starting flag and revision images: <xsl:apply-templates select="*[contains(@class,' ditaot-d/ditaval-startprop ')]" mode="out-of-line"/>
- Create ending flag and revision images: <xsl:apply-templates select="*[contains(@class,' ditaot-d/ditaval-endprop ')]" mode="out-of-line"/>
For example, the following lines are used in DITA-OT 1.7 to process the ul element (replacing the 29 lines used in DITA-OT 1.6):<xsl:template match="*[contains(@class,' topic/ul ')]"> **<xsl:apply-templates select="*[contains(@class,' ditaot-d/ditaval-startprop ')]" mode="out-of-line"/>** <xsl:call-template name="setaname"/> <ul> <xsl:call-template name="commonattributes"/> <xsl:apply-templates select="@compact"/> <xsl:call-template name="setid"/> <xsl:apply-templates/> </ul> **<xsl:apply-templates select="*[contains(@class,' ditaot-d/ditaval-endprop ')]" mode="out-of-line"/>** <xsl:value-of select="$newline"/> </xsl:template>
###### Migrating start-flags-and-rev and end-flags-and-rev
- `start-flags-and-rev` is equivalent to calling `start-flagit` followed by `start-revflag`; it should be migrated as in the previous section.
- `end-flags-and-rev` is equivalent to calling `end-revflag` followed by `end-flagit`; it should be migrated as in the previous section.
###### Migrating revblock and revtext
Calls to these two templates can be replaced with a simple call to xsl:apply-templates/.
###### Migrating modes outputContentsWithFlags and outputContentsWithFlagsAndStyle
Processing an element with either of these modes can be replaced with a simple call to xsl:apply-templates/.
###### Migrating mode="elementname-fmt"
Prior to DITA-OT 1.7, many elements were processed with the following logic:Match element Set variable to determine if revisions are active and $DRAFT is on If active create division with rev style process element with mode="elementname-fmt" end division Else process element with mode="elementname-fmt" Match element with mode="elementname-fmt" Process as needed
Beginning with DITA-OT 1.7, styling from revisions is handled automatically with the `commonattributes` template. This means there is no need for the extra testing, or the indirection to `mode="elementname-fmt"`. These templates are deprecated, and element processing will move into the main element rule. Overrides that include this indirection may remove it; overrides should also be sure to match the default rule, rather than matching with `mode="elementname-fmt"`.
##### Migrating to release 1.6
*In DITA-OT 1.6, various `demo` plug-ins were removed along with many deprecated properties, targets, templates and modes. The PDF2 transformation no longer supports the beta version of DITA from IBM, the "bkinfo" demo plug-in, or `layout-masters.xml` configuration.*
Support for the old DITAVAL format (used before OASIS added DITAVAL to the standard in 2007) has been removed.
The `demo` folder has been deprecated and the following plug-ins have been moved to the `plugins` folder:
|old path|new path|
|-|-|
|`demo/dita11`|`plugins/org.dita.specialization.dita11`|
|`demo/dita132`|`plugins/org.dita.specialization.dita132`|
|`demo/eclipsemap`|`plugins/org.dita.specialization.eclipsemap`|
|`demo/fo`|`plugins/org.dita.pdf2`|
|`demo/tocjs`|`plugins/com.sophos.tocjs`|
|`demo/h2d`|`plugins/h2d`|
|`demo/legacypdf`|`plugins/legacypdf`|
The remaining plug-ins in the demo folder have been moved to a separate repository at github.com/dita-ot/ext-plugins.
The deprecated property `dita.input.valfile` should be replaced with the new argument property `args.filter`.
The `dita-preprocess` target has been removed and dependencies should be replaced with a target sequence `build-init, preprocess`.
Support for the `args.message.file` argument has been removed as message configuration has become static configuration.
The `workdir` processing instruction has been deprecated in favor of `workdir-uri`. The only difference between the two processing instructions is that `workdir-uri` contains a URI instead of a system path.
###### Pre-processing
The following deprecated templates and modes have been removed in topic pull stylesheets:
- inherit
- get-stuff
- verify-type-attribute
- classval
- getshortdesc
- getlinktext
- blocktext
- figtext
- tabletext
- litext
- fntext
- dlentrytext
- firstclass
- invalid-list-item
- xref
###### PDF2
The following deprecated items are no longer supported in the PDF transform:
- Support for the beta version of DITA, available from IBM before the OASIS standard was created in 2005.
- Support for the "bkinfo" demo plug-in, used to support book metadata before OASIS created the BookMap format in 2007.
- Support for `layout-masters.xml` configuration. Plug-ins should use the `createDefaultLayoutMasters` template instead.
The following extension-points have been added:
- `dita.conductor.pdf2.param` to add XSLT parameters to XSL FO transformation.
Custom PDF2 shell stylesheets need to be revised to not include separate IBM and OASIS DITA stylesheets. The `*_1.0.xsl` stylesheets have been removed and their imports must be removed from shell stylesheets.
The following template modes have been deprecated:
- toc-prefix-text
- toc-topic-text
The following named templates have been removed:
- processTopic
- createMiniToc
- processTopicTitle
- createTopicAttrsName
- processConcept
- processReference
- getTitle
- placeNoteContent
- placeImage
- processUnknowType
- insertReferenceTitle
- buildRelationships
- processTask
The main FO generation process now relies on the merging process to rewrite duplicate IDs. The default merging process did this already in previous releases, but now also custom merging processes must fulfill the duplicate ID rewrite requirement.
###### XHTML
The following named templates have been deprecated:
- make-index-ref
The following deprecated templates have been removed:
- revblock-deprecated
- revstyle-deprecated
- start-revision-flag-deprecated
- end-revision-flag-deprecated
- concept-links
- task-links
- reference-links
- relinfo-links
- sort-links-by-role
- create-links
- add-linking-attributes
- add-link-target-attribute
- add-user-link-attributes
The removed templates have been replaced by other templates in earlier releases and plug-ins should be changed to use the new templates.
###### ODT
The following deprecated templates have been removed:
- revblock-deprecated
- revstyle-deprecated
- start-revision-flag-deprecated
- end-revision-flag-deprecated
The removed templates have been replaced by other templates in earlier releases and plug-ins should be changed to use the new templates.
##### Migrating to release 1.5.4
*DITA-OT 1.5.4 adds new extension points to configure behavior based on file extensions, declare print transformation types and add mappings to the PDF configuration catalog file. PDF output supports mirrored page layout and uses new font family definitions. Support for several new languages was added for PDF and XHTML output.*
###### Configuration properties file changes
In previous versions, the `lib/configuration.properties` file was generated by the integration process. Integration has been changed to generate `lib/org.dita.dost.platform/plugin.properties` and the role of the old `lib/configuration.properties` has been changed to contain defaults and configuration options, such as default language.
The `dita.plugin.org.dita.*.dir` properties have been changed to point to the DITA-OT base directory.
To allow access to configuration files, the `lib` directory needs to be added to the Java classpath.
###### New plug-in extension points
New plug-in extension points have been added allow configuring DITA-OT behavior based on file extensions.
|Extension point|Description|Default values|
|-|-|-|
|`dita.topic.extension`|DITA topic|`.dita`, `.xml`|
|`dita.map.extensions`|DITA map|`.ditamap`|
|`dita.html.extensions`|HTML file|`.html`, `.htm`|
|`dita.resource.extensions`|Resource file|`.pdf`, `.swf`|
Both HTML and resource file extensions are used to determine if a file in source is copied to output.
A new plug-in extension point has been added to declare transformation types as print types.
|Extension point|Description|
|-|-|
|`dita.transtype.print`|Declare transformation type as a print type.|
The `print_transtypes` property in `integrator.properties` has been deprecated in favor of `dita.transtype.print`.
###### Plugin URI scheme
Support for the plugin URI scheme has been added to XSLT stylesheets. Plug-ins can refer to files in other plug-ins without hard-coding relative paths, for example:
```xml
<xsl:import href="plugin:org.dita.pdf2:xsl/fo/topic2fo_1.0.xsl"/>
```
###### XHTML
Support for the following languages has been added:
- Indonesian
- Kazakh
- Malay
###### PDF
Support for mirrored page layout was added. The default is the unmirrored layout. The following XSLT configuration variables have been deprecated:
- `page-margin-left`
- `page-margin-right`
The following variables should be used instead to control page margins:
- `page-margin-outside`
- `page-margin-inside`
The `args.bookmap-order` property has been added to control how front and back matter are processed in bookmaps. The default is to reorder the frontmatter content as in previous releases.
A new extension point has been added to add mappings to the PDF configuration catalog file.
|Extension point|Description|
|-|-|
|`org.dita.pdf2.catalog.relative`|Configuration catalog includes.|
Support for the following languages has been added:
- Finnish
- Hebrew
- Romanian
- Russian
- Swedish
PDF processing no longer copies images or generates XSL FO to output directory. Instead, the temporary directory is used for all temporary files and source images are read directly from source directory. The legacy processing model can be enabled by setting `org.dita.pdf2.use-out-temp` to true in configuration properties; support for the legacy processing model may be removed in future releases.
Support for FrameMaker index syntax has been disabled by default. To enable FrameMaker index syntax, set `org.dita.pdf2.index.frame-markup` to true in configuration properties.
A configuration option has been added to disable internationalization (I18N) font processing and use stylesheet-defined fonts. To disable I18N font processing, set `org.dita.pdf2.i18n.enabled` to `false` in configuration properties.
The XSLT parameters `customizationDir` and `fileProfilePrefix` have been removed in favor of the `customizationDir.url` parameter.
A new shell stylesheet has been added for FOP and other shell stylesheets have also been revised. Plug-ins which have their own shell stylesheets for PDF processing should make sure all required stylesheets are imported.
Font family definitions in stylesheets have been changed from Sans, Serif, and Monospaced to sans-serif, serif, and monospace, respectively. The I18N font processing still uses the old logical names and aliases are used to map the new names to old ones.
### Rebuilding the DITA-OT documentation
*When you add or remove plug-ins, you can rebuild the documentation to update the information on the extension points, messages, and parameters that are available in your environment.*
DITA-OT ships with a Gradle build script that enables you to rebuild the toolkit documentation. The build script reads the toolkit’s plug-in configuration and automatically regenerates topics and properties file templates based on the extension points, messages, and parameters provided by the installed plug-ins.
> **[ATTENTION]** If you have installed new plug-ins, you may need to add the corresponding generated topics to the DITA maps to include the new information in the output.
1. Change to the `docsrc/` subdirectory of the DITA-OT installation.
2. Run one of the following commands. The `target` parameter is optional and specifies a transformation type. It takes the following values: html htmlhelp pdf If you do not specify a target, HTML5 and PDF output is generated.
  - On Linux and macOS: ./gradlew `target`
  - On Windows: gradlew.bat `target`
## Error messages and troubleshooting
*This part contains information about problems that you might encounter and how to resolve them.*
### Logging build information
*When you run DITA-OT, key information is logged on the screen. This information can also be written to a log file. If you encounter a problem, you can analyze this information to determine the source of the problem and then take action to resolve it.*
The logging behavior varies depending on whether you use the `dita` command or Ant to invoke a toolkit build.
- **`dita` command**: By default, only warning and error messages are written to the screen. For more information, enable verbose logging with `dita` `--verbose`. Verbose logging prints additional information to the console, including directory settings, effective values for Ant properties, input/output files, and informational messages to assist in troubleshooting. To enable debug logging, use `dita` `--debug`. Debug logging prints considerably more additional information. The debug log includes all information from the verbose log, plus details on Java classes, additional Ant properties and overrides, pre-processing filters, parameters, and stages, and the complete build sequence. [ATTENTION] Debug logging requires additional resources and can slow down the build process, so it should only be enabled when further details are required to diagnose problems. To write the log to a file, use `dita` `--logfile`=`file` and specify the path to the log file. Unless an absolute path is specified, the value will be interpreted relative to the current directory. Use `dita` `--logger`=`json` to generate a structured log in JSON format. Each log message generates a JSON object on its own line. If log is written to a file with `--logfile`, the log will be generated as a JSON array where each log message is a JSON object as an array item.
- **Ant**: By default, status information is written to the screen. If you issue the `-l` parameter, the build runs silently and the information is written to a log file with the name and location that you specified.
#### Using other Ant loggers
You also can use other Ant loggers; see Listeners & Loggers in the Ant documentation for more information.
For example, you can use the **AnsiColorLogger** to colorize the messages written on the screen.
- **`dita` command**: To use a custom Ant logger with the `dita` command, add the logger to the `ANT_ARGS` environment variable by calling the following command before calling the `dita` command: export ANT_ARGS="-logger org.apache.tools.ant.listener.AnsiColorLogger" Now you will get colorized messages when the `dita` command runs. [TIP] Environment variables can also be set permanently. See How do I set or change the PATH system variable? for information on how to set the PATH environment variable. You can set the `ANT_ARGS` environment variable in the same way.
- **Ant**: If you prefer to launch DITA-OT directly from Ant, you can also add the logger to the `ANT_ARGS` environment variable, as explained above. You can also set the logger with the `-logger` parameter when calling Ant. ant -logger org.apache.tools.ant.listener.AnsiColorLogger
#### FOP debug logging
In PDF processing with Apache FOP, DITA-OT uses the Simple Logging Facade for Java (SLF4J) for better control and formatting of FOP log messages. To reduce noise on the console, all FOP messages are set to the Info level and hidden by default.
To enable debug logging, modify the `config/logback.xml` file or add your own `logback.xml` to the classpath with a higher priority to override the default settings. For more information, see the Logback configuration documentation.
> **[ATTENTION]** Enabling FOP debug logging will dramatically increase the size of generated log files.
### Enabling debug mode
*Debug logging prints considerably more additional information. The debug log includes all information from the verbose log, plus details on Java classes, additional Ant properties and overrides, pre-processing filters, parameters, and stages, and the complete build sequence. The debug log can help you determine the root cause of a problem.*
1. From the command prompt, add the following parameters: Application Parameters `dita` command `--debug`, `-debug`, or `-d` Ant `-v -Dargs.debug=yes` You also can add a property element to an Ant target in your build file, for example: <property name="args.debug" value="yes"/> [ATTENTION] Debug logging requires additional resources and can slow down the build process, so it should only be enabled when further details are required to diagnose problems.
### DITA-OT error messages
*This topic lists each error message generated by the toolkit and provides additional information that might be helpful in understanding and resolving the error condition. If your toolkit installation includes custom plug-ins that define additional messages, you can add to this list by rebuilding the DITA-OT documentation.*
Each message ID is composed of a message prefix, a message number, and a letter that indicates the severity.
The toolkit uses the following severity scale:
- **`INFO`**: Informational messages are indicated with the letter `I` at the end of the message ID. They highlight the progress of transformation and call attention to conditions of which you should be aware. For example, draft comments are enabled and will be rendered in the output.
- **`WARN`**: Warnings are issued when the toolkit encounters a problem that should be corrected. Processing will continue, but the output might not be as expected. Warnings are indicated with the letter `W` at the end of the message ID.
- **`ERROR`**: Error messages are issued when the toolkit encounters a more severe problem, and the output is affected. For example, some content is missing or invalid, or the content is not rendered in the output. Errors are indicated with the letter `E` at the end of the message ID.
- **`FATAL`**: Fatal errors appear when the toolkit encounters a severe condition, processing stops, and no output is generated. Fatal errors are indicated with the letter `F` at the end of the message ID.
Plug-ins may be used to add additional messages to the toolkit. For more information, see Adding new diagnostic messages and Rebuilding the DITA-OT documentation.
**DITA-OT error messages**
|Message ID|Severity|Message text|Additional details|
|-|-|-|-|
|DOTA001F|Fatal|'`%1`' is not a recognized transformation type. Supported transformation types are dita, eclipsehelp, html5, htmlhelp, markdown, markdown_gitbook, markdown_github, pdf, pdf2, validate, xhtml.|Default transformation types that ship with the toolkit include dita, eclipsehelp, html5, htmlhelp, markdown variants, pdf (or pdf2), and xhtml. Additional transformation types may be available if toolkit plug-ins are installed.|
|DOTA002F|Fatal|Input not specified, or specified using the wrong parameter.|The input parameter was not specified, so there is no DITA or DITAMAP file to transform. Ensure the parameter is set properly; see DITA-OT common parameters (args.input) if you are unsure how to specify the input file.|
|DOTA003F|Fatal|Cannot find the user-specified XSLT stylesheet '`%1`'.|An alternate stylesheet was specified to run in place of the default XSLT output process, but that stylesheet could not be loaded. Correct the parameter value to specify a valid stylesheet.|
|DOTA004F|Fatal|Invalid file name extension '`%1`'. The '.dita' and '.xml' file name extensions are supported for DITA topics.|This optional parameter is used to set an extension for DITA topic documents in the temporary processing directory. Only "dita", ".dita", "xml", or ".xml" are allowed.|
|DOTA006W|Warning|Absolute paths on the local file system are not supported for the CSSPATH parameter. Use a relative path or full URI instead.|If the CSSPATH uses an absolute path, it should be one that can still be accessed after the files are moved to another system (such as `http://www.example.org/`). Absolute paths on the local file system will be broken if the content is moved to a new system.|
|DOTA007E|Error|Cannot find the running-footer file '`%1`'. Check the value to ensure it is specified correctly.|The running footer file, which contains content to be added to the bottom of each XHTML output topic, cannot be located or read. This is usually caused by a typo in the parameter value. You should also make sure the value is not specified with `file:` as a prefix.|
|DOTA008E|Error|Cannot find the running-header file '`%1`'. Check the value to ensure it is specified correctly.|The running header file, which contains content to be added to the top of each XHTML output topic, cannot be located or read. This is usually caused by a typo in the parameter value. You should also make sure the value is not specified with `file:` as a prefix.|
|DOTA009E|Error|Cannot find the specified heading file '`%1`'. Check the value to ensure it is specified correctly.|The running heading file, which contains content to be added to the head section of each HTML output topic, cannot be located or read. This is usually caused by a typo in the parameter value. You should also ensure that the value is not specified with `file:` as a prefix.|
|DOTA011W|Warning|The '`%1`' argument is deprecated. This argument is no longer supported.| |
|DOTA012W|Warning|The '`%1`' argument is deprecated. Use the '`%2`' argument instead.| |
|DOTA013F|Fatal|Cannot find the specified DITAVAL file '`%1`'.| |
|DOTA014W|Warning|The @`%1` attribute is deprecated. Use the @`%2` attribute instead.| |
|DOTA015F|Fatal|The internal property '`%1`' may not be set directly. Use the '`%2`' property instead.| |
|DOTA066F|Fatal|Cannot find the user-specified XSLT stylesheet '`%1`'.|An alternate stylesheet was specified to run in place of the default XSL-FO output process, but that stylesheet could not be loaded. Correct the parameter value to specify a valid stylesheet.|
|DOTA067W|Warning|Ignoring <index-see> '`%1`' inside parent index entry '`%2`' because the parent term contains term children.|According to the OASIS DITA Specification, the index-see element should be ignored if the parent indexterm contains other indexterm children.|
|DOTA068W|Warning|Ignoring <index-see-also> '`%1`' inside parent index entry '`%2`' because the parent term contains term children.|According to the OASIS DITA Specification, the index-see-also element should be ignored if the parent indexterm contains other indexterm children.|
|DOTA069F|Fatal|The input resource '`%1`' cannot be located or read. Make sure '`%1`' exists and that you have permission to access it.|Make sure the input file path and file name were entered correctly.|
|DOTA069W|Warning|Target '`%1`' is deprecated. Remove references to this target from your custom XSLT or plug-ins.| |
|DOTJ005F|Fatal|Failed to create new instance for '`%1`'. Make sure '`%1`' exists and that you have permission to access it.||
|DOTJ007E|Error|Duplicate condition in filter file for rule '`%1`'. Using the first condition found.| |
|DOTJ007I|Info|Duplicate condition in filter file for rule '`%1`'. Using the first condition found.| |
|DOTJ007W|Warning|Duplicate condition in filter file for rule '`%1`'. Using the first condition found.| |
|DOTJ009E|Error|Cannot overwrite the '`%1`' resource with '`%2`'. The modified result may not be available to the following transformation steps. Check if the resource is locked by some other application during the transformation process.|The transformation was unable to create certain files; results may not be as expected.|
|DOTJ012F|Fatal|Failed to parse the input resource '`%1`'.|This message may indicate an invalid input (such as a PDF accidentally specified as input rather than a DITA map file), an input file that uses elements that are not allowed, or a DITA file that has errors and cannot be parsed as XML. You could also be using a specialized DITA document type that needs external plug-ins to be parsed correctly. The message issued by the XML parser should provide additional information to help diagnose the cause.|
|DOTJ013E|Error|Failed to parse the referenced resource '`%1`'.|This message may indicate a reference to an invalid file (such as a PDF or unknown XML file referenced as if it was DITA), a file that uses elements that are not allowed, or a DITA file that has errors and cannot be parsed as XML. You could also be using a specialized DITA document type that needs external plug-ins to be parsed correctly. The message issued by the XML parser should provide additional information to help diagnose the cause.|
|DOTJ014W|Warning|Found an <indexterm> element with no content. Setting the term to '***'.|An empty indexterm element was found, and will appear in the index as `***`. This index term should be removed from the source.|
|DOTJ018I|Info|The '`%1`' log file was written to the '`%2`' directory. Any messages from the transformation process are available in the log; additional details about each message may be available in the documentation.| |
|DOTJ020W|Warning|The '`%2`' plug-in cannot be loaded because it requires at least one plug-in in '`%1`'. Make sure all prerequisite plug-ins are properly installed.|This message appears when one plug-in requires another to function correctly, but the required dependency is not found. The installed plug-in will be ignored.|
|DOTJ021E|Error|No output generated for '`%1`' because all content has been filtered out by DITAVAL 'exclude' conditions, or the resource is not valid DITA. Check the '`%1`' resource and the DITAVAL file to see if this is the intended result.| |
|DOTJ021W|Warning|No output generated for '`%1`' because all content has been filtered out by DITAVAL 'exclude' conditions, or the resource is not valid DITA. Check the '`%1`' resource and the DITAVAL file to see if this is the intended result.|This may appear if filter conditions on the root element of a topic cause the entire topic to be filtered out. To remove this message, move any filter conditions to the topic reference to prevent the build from accessing this resource.|
|DOTJ022F|Fatal|Failed to parse the input resource '`%1`' because all of its content has been filtered out. This can happen if the resource has filter conditions on the root element, and a DITAVAL file excludes all content based on those conditions.|To remove this message, update the filtering conditions in the input file or the DITAVAL file to permit access to the content, or move filter conditions to the topic reference to prevent the build from accessing this resource.|
|DOTJ023E|Error|The specified image file '`%1`' is not available. It is not included in the output. Make sure '`%1`' exists and that you have permission to access it.|Check whether the image exists in the source location or already exists in the output directory.|
|DOTJ025E|Error|The input to the 'topic merge' process cannot be found. Correct any earlier errors and try the build again, or see the documentation for additional details.|This message should only appear in the following cases: Earlier errors in the build prevented this step of the transformation from running; correct any errors and try the build again. An Ant build or plug-in is directly calling the toolkit’s topic merge module, and is doing so improperly; in this case the Ant build or plug-in needs to be fixed. In the past, problems have been encountered when calling this module with an absolute path; this should no longer be an issue, but may be fixed in older releases by updating the Ant build or plug-in.|
|DOTJ026E|Error|The 'topic merge' process did not generate any output. Correct any earlier errors and try the build again, or see the documentation for additional details.|This message should only appear if an Ant build or plug-in is directly calling the toolkit’s topic merge module, or if earlier errors resulted in problems with some of the content. If the topic merge module is called correctly, then this indicates a program error that should be reported to the DITA-OT development team via the GitHub issues tracker.|
|DOTJ028E|Error|No @format attribute was found on a reference to the '`%1`' resource, which does not appear to be DITA. If this is not a DITA resource, set the @format attribute to an appropriate value; otherwise set the @format attribute to 'dita'.|When referencing a non-DITA file, the format attribute should indicate the type of file referenced (such as `html` for HTML topics or `pdf` for PDF files). Otherwise, the toolkit may attempt to parse the referenced document as a DITA topic.|
|DOTJ029I|Info|No @domains attribute was found for the <`%1`> element. This generally indicates that the grammar files (such as DTDs or schemas) were not developed properly according to the DITA specification.|The domains attribute is used in specialized DITA documents to help determine which domain elements are legal. This message will only appear if a DITA specialization was not defined properly.|
|DOTJ030I|Info|No @class attribute was found for the <`%1`> element. Processing as an unknown or non-DITA element.|All specialized DITA elements must define a class attribute to provide ancestry information. This message will only appear if a specialized DITA element did not define a class attribute, or if non-DITA elements are included in a DITA context.|
|DOTJ031I|Info|No rule for '`%1`' was found in the DITAVAL file. Using the default action, or a parent prop action if specified. To remove this message, specify a rule for '`%1`' in the DITAVAL file.|This informational message is intended to help you catch filter conditions that may have been specified improperly; if the value is correct, no action is needed.|
|DOTJ033E|Error|No valid content found in the referenced resource '`%1`' during chunk processing. Specify an existing and valid topic for the topic reference.||
|DOTJ034F|Fatal|Failed to parse the input resource '`%1`' (the content is not valid). If '`%1`' does not have a DOCTYPE declaration, make sure that all @class attributes are present.|DITA processing is based on class attributes defined for every element. Usually these are defaulted in the DTD or schema; if no DTD or schema is used, the class attributes must be explicitly included in the map or topic.|
|DOTJ035F|Fatal|The '`%1`' resource is outside the scope of the input directory. To lower the severity level, use the Ant parameter 'outer.control', and set the value to 'warn' or 'quiet'. Otherwise, move the '`%1`' resource to the directory where the input map or topic is stored.|This message appears when a topic is outside the scope of the map; for example, if the main input map references `"../other-directory/some.dita"`. The result would cause an output file to be created outside of the output directory. See DITA-OT common parameters (`outer.control` and `generate.copy.outer`) for details.|
|DOTJ036W|Warning|The '`%1`' resource is outside the scope of the input directory.|This message appears when a topic is outside the scope of the map; for example, if the main input map references `"../other-directory/some.dita"`. The result would cause an output file to be created outside of the output directory. If you do not want to see the warning message, use the `outer.control` parameter and set the value to quiet. Otherwise, move the referenced file into the input directory. See DITA-OT common parameters (outer.control and generate.copy.outer) for details.|
|DOTJ037W|Warning|The XML schema and DTD validation function of the parser is turned off. For correct processing, make sure the input is normalized DITA with @class attributes included.|DITA processing is based on class attributes defined for every element. Usually these are defaulted in the DTD or schema; if no DTD or schema is used, the class attributes must be explicitly included in the map or topic.|
|DOTJ038E|Error|The <`%1`> element is specialized from unrecognized metadata. Make sure that the <`%1`> element is specialized from an existing metadata element in the core DITA vocabulary.|This appears to indicate an error in creating specialized metadata elements. Check that the document type you are using is complete and complies with DITA specialization rules.|
|DOTJ039E|Error|There is no target specified for the conref push action 'pushafter'. Specify a @conref target and set the 'mark' @conaction on the element that precedes the current element.|See Conref Push in the DITA specification for details on expected syntax for this function.|
|DOTJ040E|Error|An element uses the conref push action 'pushreplace', but no @conref attribute is defined. Specify a @conref target with the ID of the content you want to replace.|See Conref Push in the DITA specification for details on expected syntax for this function.|
|DOTJ041E|Error|The @conref attribute value '`%1`' uses invalid syntax. The value must contain '#' followed by a topic or map ID, optionally followed by '/elemID' for a sub-topic element.|The conref attribute must be a URI reference to a DITA element. See URI-based addressing in the DITA specification for details on the expected syntax.|
|DOTJ042E|Error|Two elements both use conref push to replace the target '`%1`'. Delete one of the duplicate 'pushreplace' actions.|The conref push function was used to replace a single element with two or more alternatives. Only one element may directly replace another using conref push. For more information about the conref `pushreplace` action, see The conaction attribute in the DITA specification.|
|DOTJ043W|Warning|The conref push function is trying to replace an element <`%1`> that does not exist in the '`%2`' resource. Update the reference to refer to a valid target.|The target for a conref push action does not exist; make sure that the syntax is correct and that the target exists. See URI-based addressing in the DITA specification for details on the expected syntax. If the syntax is correct, it is possible that the target was filtered out of your build using a DITAVAL file.|
|DOTJ044W|Warning|There is a redundant conref push action 'pushbefore'. Make sure that 'mark' and 'pushbefore' occur in pairs.|For details on the expected syntax for this function, see The conaction attribute in the DITA specification.|
|DOTJ045I|Info|The key '`%1`' is defined more than once in the same map.|This informational message is intended to help you catch catch duplicate key definitions; if the keys are defined as expected, no action is needed.|
|DOTJ046E|Error|The @conkeyref attribute value '`%1`' cannot be resolved because it does not contain a key or the key is not defined. Using the @conref attribute as fallback if it exists.|See the conkeyref definition for details on expected syntax and usage.|
|DOTJ047I|Info|Unable to find key definition for key reference '`%1`' in root scope. Using the @href attribute as fallback if it exists.|This message is intended to help you locate incorrectly specified keys; if the key was specified correctly, this message may be ignored.|
|DOTJ048I|Info|Unable to find key definition for key reference '`%1`' in scope '`%2`'. Using the @href attribute as fallback if it exists.| |
|DOTJ049W|Warning|The @`%1` attribute value '`%3`' on the <`%2`> element does not comply with the specified subject scheme. According to the subject scheme map, the following values are valid for the @`%1` attribute: '`%4`'.|A DITA Subject Scheme map was used to limit values that are available to the specified attribute. Correct the attribute value so that it uses one of the allowed values.|
|DOTJ050W|Warning|Found an <index-see> or <index-see-also> reference to the term '`%1`', but that term is not defined in the index.|The Eclipse index will contain a value such as "See also otherEntry", but otherEntry does not exist in this index. The index reference will be broken unless this plug-in is *always* loaded into Eclipse with another plug-in that defines otherEntry as an index term.|
|DOTJ051E|Error|Unable to load target for coderef '`%1`'. Make sure '`%1`' exists and that you have permission to access it.|The target for a coderef element, which specifies an external text-based file, could not be located or loaded. Make sure the reference is correct. For security reasons, references to code samples outside of the scope of the map directory are not supported by default, as this could allow a reference to access and display any restricted or hidden file on the system. If you are certain that the path is valid and the file should be loaded, the current workaround is to set a parameter to allow these references. See DITA-OT common parameters (outer.control and generate.copy.outer) for details.|
|DOTJ052E|Error|Unsupported code reference charset '`%1`'. See the documentation for supported character set values on the @format attribute.|DITA-OT supports a special syntax on coderef elements to specify the character set of the target document. See Extended codeblock processing for details on the expected syntax.|
|DOTJ053W|Warning|The input resource '`%1`' is not a valid DITA filename. Check '`%1`' to see if it is correct. The '.dita' and '.xml' file name extensions are supported for DITA topics.|By default, DITA-OT supports the `.dita` and `.xml` file name extensions for DITA topics, as mandated by the DITA specification. Make sure your topics use one of these extensions, or configure the toolkit to allow additional extensions.|
|DOTJ054E|Error|Unable to parse invalid @`%1` attribute value '`%2`'.|This message indicates that the href value specified in `%1` does not use proper URI syntax. This may occur when href includes characters that should be escaped (such as the space character, which should be `%20` when in a URI). In strict processing mode this will cause a build failure; in other processing modes the build will continue using the value in `%2`.|
|DOTJ055E|Error|Invalid key name '`%1`'. Key names consist of URI characters and may not contain '{', '}', '[', ']', '/', '#', '?' or whitespace.| |
|DOTJ056E|Error|Invalid @xml:lang attribute value '`%1`'. Check the correct value for the target language.| |
|DOTJ057E|Error|The @id attribute value '`%1`' is not unique within the topic that contains it.| |
|DOTJ058E|Error|Both the @`%1` and @`%2` attributes are defined. A single element may not contain both generalized and specialized values for the same attribute.| |
|DOTJ059E|Error|Invalid key scope name '`%1`'.| |
|DOTJ060W|Warning|The '`%1`' key is used in a @conkeyref attribute but it is not bound to a DITA topic or map. Cannot resolve '`%2`' as a valid content key reference.| |
|DOTJ061E|Error|Topic reference target is a DITA map but the @format attribute has not been set. Set the @format attribute value to 'ditamap'.| |
|DOTJ062E|Error|Invalid @`%1` attribute value '`%2`'.| |
|DOTJ063E|Error|The @cols attribute is set to '`%1`' but the number of <colspec> elements was '`%2`'. Check the number of columns in the table.| |
|DOTJ064W|Warning|The @chunk attribute uses both 'to-content' and 'by-topic' that conflict with each other. Ignoring the 'by-topic' token.| |
|DOTJ065I|Info|Branch filter generated topic '`%1`' is used more than once. Renaming '`%1`' to '`%2`'.| |
|DOTJ066E|Error|No @id attribute on topic type element '`%1`'. Using generated ID '`%2`'.| |
|DOTJ067E|Error|No @id attribute on topic type element '`%1`'.| |
|DOTJ068E|Error|Conref action 'mark' without conref target.|A conref `mark` action has been used to mark a target element without a corresponding content reference target. This may occur when the order of the marked element and the pushed element is reversed.|
|DOTJ069E|Error|Circular key definition '`%1`'.|A circular reference was found in key definitions: a series of key references where the last key references the first. This may occur if a topicref element contains both a key name in the keys attribute and a reference to the same key in the keyref attribute, or if a keyref attribute points to a key that refers back to the referencing element. To resolve this issue, change the target of the keyref so the key is defined by pointing to a resource other than itself.|
|DOTJ070I|Info|An invalid @class attribute '`%1`' was found for the <`%2`> element. Processing as an unknown or non-DITA element.|When a class attribute does not use the expected syntax, this usually indicates that class has been explicitly set on a DITA element. The attribute should be removed from the document so that the expected default value can be automatically used. If this is a non-DITA element, it needs to be placed inside a foreign element so that is not validated against DITA rules.|
|DOTJ071E|Error|Cannot find the specified DITAVAL file '`%1`'.|Make sure the DITAVAL file exists. If more than one DITAVAL file is specified, ensure that the paths are delimited using the file path separator character appropriate for your operating system (semicolon ‘`;`’ on Windows, or colon ‘`:`’ on macOS or Linux).|
|DOTJ072E|Error|Email link without correct @format attribute. Using @format attribute value 'email'.| |
|DOTJ073E|Error|Email link without correct @scope attribute. Using @scope attribute value 'external'.| |
|DOTJ074W|Warning|The @rev attribute cannot be used with the <prop> filter.| |
|DOTJ075W|Warning|Absolute link '`%1`' without correct @scope attribute. Using @scope attribute value 'external'.| |
|DOTJ076W|Warning|Absolute link '`%1`' without correct @scope attribute.| |
|DOTJ077F|Fatal|Invalid @action attribute '`%1`' on DITAVAL property.| |
|DOTJ078F|Fatal|The input resource '`%1`' cannot be loaded. Make sure the grammar files (such as DTDs or schemas) for this document type are properly referenced and installed.| |
|DOTJ079E|Error|The '`%1`' resource cannot be loaded. Make sure the grammar files (such as DTDs or schemas) for this document type are properly referenced and installed.| |
|DOTJ080W|Warning|Integrator configuration '`%1`' has been deprecated. Use plug-in configuration '`%1`' instead.| |
|DOTJ081W|Warning|Ignoring empty @conref attribute.| |
|DOTJ082E|Error|Processing table cell failed.| |
|DOTJ083E|Error|The resource referenced as '`%1`' is capitalized differently on disk.| |
|DOTJ084E|Error|Cannot read '`%1`' with the '`%2`' character set. Save the file with '`%2`' encoding.| |
|DOTJ085E|Error|The '`%1`' parameter cannot be set with 'param' in project files. Use '`%2`' instead.| |
|DOTJ086W|Warning|Split @chunk attribute found on <`%1`> element that does not reference a topic. Ignoring chunk operation.| |
|DOTJ087W|Warning|Found @chunk attribute with value '`%1`' inside combine chunk. Ignoring chunk operation.| |
|DOTJ088E|Error|XML parsing error: `%1`| |
|DOTX001W|Warning|No string named '`%1`' was found for language '`%2`'. Using the default language '`%3`'. Add a mapping between default language and desired language for the string '`%1`'.|This build uses generated text, such as the phrase “Related information” (which is generated above many link groups). The toolkit was unable to locate the string `%1` for your specified language, so the text will appear in the default language. This generally indicates that the toolkit’s strings need to be updated to support your language, or that your language setting is incorrect.|
|DOTX002W|Warning|The @title attribute or element in the DITA map is required for Eclipse output.|The Eclipse help system requires a title in the project files generated from your map. Add a title to your input map to get valid Eclipse help output.|
|DOTX003I|Info|The @anchorref attribute should either reference another DITA map or an Eclipse XML TOC file. The value '`%1`' does not appear to reference either.|Eclipse uses anchor references to connect with other TOC files. For this to work in content generated from a DITA map, the anchorref element must reference either an existing Eclipse TOC XML file, or another DITA map (which will presumably also be converted to an Eclipse TOC).|
|DOTX004I|Info|Found a <navref> element that does not reference anything. The <navref> element should either reference another DITA map or an Eclipse XML TOC file.|Eclipse builds use DITA’s navref element to pull in other Eclipse TOC files. The build found a navref element that does not reference any other file; the element will be ignored.|
|DOTX005E|Error|Unable to find navigation title for reference to '`%1`'. Using '`%1`' as the title in the Eclipse Table of Contents.|To remove this message, provide a navigation title for the referenced object in the map or topic, or make sure you are referencing a valid local DITA target.|
|DOTX006E|Error|Unknown file name extension in @href attribute value '`%1`'. References to non-DITA resources should set the @format attribute to match the resource (for example, 'txt', 'pdf', or 'html').|Set the format attribute to identify the format of the file. If the reference is to a DITA document, make sure the document uses a valid DITA extension. By default, DITA-OT supports the `.dita` and `.xml` file name extensions for DITA topics, as mandated by the DITA specification.|
|DOTX007I|Info|Only DITA topics, HTML files, and images may be included in the compiled CHM file. Ignoring reference to '`%1`'. To remove this message, set the @toc attribute to 'no' or the @processing-role attribute to 'resource-only' on the topic reference.|The HTML Help compiler will only include some types of information in the compiled CHM file; the current reference will not be included.|
|DOTX008E|Error|The resource '`%1`' cannot be loaded. Make sure '`%1`' exists and that you have permission to access it.|The name of the file in this message may have been changed to use a standard DITA topic file name extension (`.dita` or `.xml`) instead of the original extension used by the file; it may also include a path to the temporary directory rather than to the original.|
|DOTX008W|Warning|The resource '`%1`' cannot be loaded, and no navigation title is specified for the table of contents.|To fix the table of contents, specify a navigation title in your map or make sure the referenced file is local and can be accessed. The name of the file in this message may have been changed to use a standard DITA topic file name extension (`.dita` or `.xml`) instead of the original extension used by the file; it may also include a path to the temporary directory rather than to the original.|
|DOTX009W|Warning|Cannot retrieve a title from '`%1`'. Using '`%2`' instead.|No title was found in the specified topic, so the table of contents will use the indicated fallback value for this topic.|
|DOTX010E|Error|Unable to find the @conref target '`%1`'. Check '`%1`' to see if the target resource exists.|The conref attribute must be a URI reference to an existing DITA element. See URI-based addressing in the DITA specification for details on the expected syntax. The name of the file in this message may have been changed to use a standard DITA topic file name extension (`.dita` or `.xml`) instead of the original extension used by the file; it may also include a path to the temporary directory rather than to the original. If the target element exists in your source file, check to make sure it is not filtered out of the build with a DITAVAL file (which will remove the target before conref processing runs). This message may also appear if the path to either the source file or the content reference target exceeds the platform’s maximum path length in bytes.|
|DOTX011W|Warning|There is more than one possible target for the @conref attribute value '`%1`'. Using the first value found. Remove the duplicate ID in the referenced resource.|When pulling content with a conref attribute, you may only pull from a single element, but the target ID appears twice in the referenced topic. The name of the file in this message may have been changed to use a standard DITA topic file name extension (`.dita` or `.xml`) instead of the original extension used by the file; it may also include a path to the temporary directory rather than to the original.|
|DOTX012W|Warning|When you conref another topic or an item in another topic, the @domains attribute of the target topic must be equal to or a subset of the current topic's @domains attribute. Put the target under an appropriate domain.|This message is deprecated and should no longer appear in any logs.|
|DOTX013E|Error|An element with the @conref attribute set to '`%1`' indirectly includes itself, which results in an infinite loop.|This may appear if (for example) you have a ph element that references another phrase, but that phrase itself contains a reference to the original. The toolkit will stop following the conref trail when this is detected; you will need to correct the reference in your source files. The name of the file in this message may have been changed to use a standard DITA topic file name extension (`.dita` or `.xml`) instead of the original extension used by the file; it may also include a path to the temporary directory rather than to the original.|
|DOTX014E|Error|The @conref attribute value '`%1`' uses invalid syntax. Content references to a map element should contain '#' followed by an ID, such as 'mymap.ditamap#mytopicrefid'.|The conref attribute must be a URI reference to a DITA element. See URI-based addressing in the DITA specification for details on the expected syntax.|
|DOTX015E|Error|The @conref attribute value '`%1`' uses invalid syntax. The value must contain '#' followed by a topic or map ID, optionally followed by '/elemID' for a sub-topic element.|The conref attribute must be a URI reference to a DITA element. See URI-based addressing in the DITA specification for details on the expected syntax. The name of the file in this message may have been changed to use a standard DITA topic file name extension (`.dita` or `.xml`) instead of the original extension used by the file; it may also include a path to the temporary directory rather than to the original.|
|DOTX016W|Warning|'`%2`' appears to reference a DITA document, but the @format attribute has inherited a value of '`%1`'. Processing as a non-DITA resource. To process as DITA, set the @format attribute to 'dita'.|This warning is intended to catch instances where a non-DITA format setting unexpectedly cascades to a DITA topic, which will prevent the topic from being processed. To remove this message, set the format attribute directly on the indicated reference. The name of the file in this message may have been changed to use a standard DITA topic file name extension (`.dita` or `.xml`) instead of the original extension used by the file; it may also include a path to the temporary directory rather than to the original.|
|DOTX017E|Error|Found a link or cross reference with an empty @href attribute. Remove the empty @href attribute or provide a value.|Found a value such as `<xref href="">link text</xref>`. The empty href attribute value is not serving a purpose and has caused problems with some tools in the past; you should remove the attribute entirely or specify a value.|
|DOTX018I|Info|The @type attribute on a topicref was set to '`%1`', but the topicref references a more specific '`%2`' topic. Note that the @type attribute cascades in maps, so the value '`%1`' may come from an ancestor topicref.|The type attribute in DITA is intended to describe the type of the target; for example, a reference to a concept topic may use `type="concept"`. Generally, this attribute is optional, and the DITA-OT build will automatically determine the value during processing. In this case, the type attribute lists a more general type than what is actually found. This is not an error, but links to this topic may not be sorted as expected.|
|DOTX019W|Warning|The @type attribute on a topicref was set to '`%1`', but the topicref references a '`%2`' topic. This may cause links to sort incorrectly in the output. Note that the @type attribute cascades in maps, so the value '`%1`' may come from an ancestor topicref.|The type attribute in DITA is intended to describe the type of the target; for example, a reference to a concept topic may use `type="concept"`. Generally, this attribute is optional, and the DITA-OT build will automatically determine the value during processing. In this case, the specified type value does not match the target, so links to this topic may not be sorted as expected.|
|DOTX020E|Error|Missing @navtitle attribute or element for peer topic '`%1`'. References must provide a navigation title when the target is not a local DITA resource.|DITA-OT is only able to dynamically retrieve titles when the target is a local (not peer or external) DITA resource.|
|DOTX021E|Error|Missing @navtitle attribute or element for non-DITA resource '`%1`'. References must provide a navigation title when the target is not a local DITA resource.|DITA-OT is only able to dynamically retrieve titles when the target is a local DITA resource.|
|DOTX022W|Warning|Unable to retrieve navtitle from target: '`%1`'. Using topicmeta linktext as the navigation title.|The build was unable to get a title from the referenced topic; instead, a navigation title will be created based on the content of the linktext element in topicmeta.|
|DOTX023W|Warning|Unable to retrieve navtitle from target: '`%1`'.|If the target is a local DITA topic, make sure the reference is correct and the topic is available. Otherwise, provide a navigation title, and ensure the scope and format attributes are set appropriately.|
|DOTX024E|Error|Missing linktext and navtitle for peer topic '`%1`'. References must provide a navigation title when the target is not a local DITA resource.|DITA-OT can only retrieve titles and link text when the target is a local DITA resource (not a peer topic).|
|DOTX025E|Error|Missing linktext and navtitle for non-DITA resource '`%1`'. References must provide a navigation title when the target is not a local DITA resource.|DITA-OT can only retrieve titles and link text when the target is a local DITA resource (not peer or external).|
|DOTX026W|Warning|Unable to retrieve linktext from target: '`%1`'. Using navigation title as fallback.|The reference to this document did not specify any link text for generated map-based links; the navigation title will be used as fallback.|
|DOTX027W|Warning|Unable to retrieve linktext from target: '`%1`'.|The referenced file did not specify any link text for generated map-based links, and no fallback text could be located. Any links generated from this reference will have incorrect link text.|
|DOTX028E|Error|Link or cross reference must contain a valid @href or @keyref attribute; no link target is specified.|The link or cross reference has no target specified and will not generate a link.|
|DOTX029I|Info|The @type attribute on a <`%1`> element was set to '`%3`', but the reference is to a more specific '`%4`' '`%2`'. This may cause links to sort incorrectly in the output.|The type attribute in DITA is intended to describe the type of the target; for example, a reference to a concept topic may use `type="concept"`. Generally, this attribute is optional, and the DITA-OT build will automatically determine the value during processing. In this case, the type attribute lists a more general type than what is actually found. This is not an error, but links to this topic may not be sorted as expected.|
|DOTX030W|Warning|The @type attribute on a <`%1`> element was set to '`%3`', but the reference is to a '`%4`' '`%2`'. This may cause links to sort incorrectly in the output.|The type attribute in DITA is intended to describe the type of the target; for example, a reference to a concept topic may use `type="concept"`. Generally, this attribute is optional, and the DITA-OT build will automatically determine the value during processing. In this case, the specified type value does not match the target, so links to this topic may not be sorted as expected.|
|DOTX031E|Error|The '`%1`' resource is not available to resolve link information.|The build attempted to access the specified file to retrieve a title or short description, but the file could not be found. If the file exists, it is possible that a DITAVAL file was used to remove the file’s contents from the build. Be aware that the path information above may not match the link in your topic.|
|DOTX032E|Error|Unable to retrieve link text from target: '`%1`'. If the target is not accessible at build time, or does not have a title, provide the link text inside the reference.|When a link or cross reference does not have content, the build will attempt to pull the target’s title for use as link text. If the target is unavailable, be sure to set the scope attribute to an appropriate value. If the target does not have a title (such as when linking to a paragraph), be sure to provide link text inside the cross reference.|
|DOTX033E|Error|Unable to generate link text for a cross reference to a list item: '`%1`'.|An xref element specifies `type="li"`, which indicates a link to a list item, but the item number could not be determined to use as link text. Specify link text inside the reference, or make sure you are referencing an available list item.|
|DOTX034E|Error|Unable to generate link text for a cross reference to an unordered list item: '`%1`'.|The cross reference goes to a list item in an unordered list. The process could not automatically generate link text because the list item is not numbered. Provide link text within the cross reference.|
|DOTX035E|Error|Unable to generate the correct number for a cross reference to a footnote: '`%1`'.|An xref element specifies `type="fn"`, which indicates a link to a footnote, but the footnote number could not be determined to use as link text. Specify link text inside the reference, or make sure you are referencing an available footnote.|
|DOTX036E|Error|Unable to generate link text for a cross reference to a dlentry (the dlentry or term cannot be found): '`%1`'.|An xref element specifies `type="dlentry"`, which indicates a link to a definition list entry, but the term could not be located to use as link text. Specify link text inside the reference, or make sure you are referencing an available definition list entry.|
|DOTX037W|Warning|No title found for this document; using '***' as HTML page title.|No title was found for the current document, so the HTML output file will set the title to `***`. This value generally appears in the title bar at the top of a browser.|
|DOTX038I|Info|Ignoring the @longdescref attribute on the <`%1`> element. Accessibility for object elements needs to be handled another way.|The object element in HTML does not support longdescref for accessibility. To make the object accessible, you may need to add text before or after the element. You may also be able to handle it with a param element inside the object.|
|DOTX039W|Warning|Required cleanup area found. To remove this message and hide the content, build without the DRAFT parameter.|This message is generated when creating draft output to help you locate all topics that need to be cleaned up; the cleanup items will appear in your output with styling that makes it stand out. The content will be hidden when the draft parameter is not active.|
|DOTX040I|Info|Draft comment area found. To remove this message and hide the comments, build without the DRAFT parameter.|This message is generated when creating draft output to help you locate all topics that have draft comments. Each comment will appear in your HTML output; the comments will be hidden when the draft parameter is not active.|
|DOTX041W|Warning|Found more than one <title> element in a <`%1`> element. Using the first one as the element title.|Because of the way XML and DITA are defined, it is generally not possible to prohibit adding a second title to a section during editing (or to force that title to come first). However, the DITA specification states that only one title should be used in a section. When multiple titles are found, only the first one will appear in the output.|
|DOTX042I|Info|DITAVAL-based flagging is not currently supported for inline phrases in XHTML; ignoring flag value on '`%1`' attribute.|If it is important to flag this piece of information, try placing a flag on the block element that contains your phrase. If you just want to have an image next to the phrase, you may place an image directly into the document.|
|DOTX043I|Info|The link to '`%1`' may appear more than once in '`%2`'.|DITA-OT is able to remove duplicate links in most cases. However, if two links to the same resource use different attributes or link text, it is possible for them to appear together. For example, if the same link shows up with `role="next"` and again with no specified role, it may show up as both the “Next topic” link and as a related link. Note that links generated from a reltable in a DITA map will have the role attribute set to `friend`.|
|DOTX044E|Error|The <area> element in an image map does not specify a link target. Add an <xref> element with a link target to the <area> element.|The area element in an image map must provide a link target for the specified area. Add an xref element as a child of area and make sure it specifies a link target.|
|DOTX045W|Warning|The <area> element in an image map should specify link text for better accessibility. Link text should be specified directly when the target is not a local DITA resource.|Cross reference text inside the area element is used to provide accessibility for screen readers that can identify different areas of an image map. If text cannot be retrieved automatically by referencing a DITA element, it should be specified directly in the cross reference.|
|DOTX046W|Warning|Area shape should be one of: default, rect, circle, poly, or blank (no value). The value '`%1`' is not recognized.|The specified value was passed as-is through to the area element in the HTML.|
|DOTX047W|Warning|Area coordinates are blank. Coordinate points for the shape need to be specified.|The area element is intended to define a region in an image map; coordinates must be specified to define that region.|
|DOTX048I|Info|To include the peer or external topic '`%1`' in your help file, you may need to recompile the CHM file after making the resource available.|The build will not look for peer or external topics before compiling your CHM file, so they may not be included. If you are referencing an actual HTML file that will not be available, it cannot be included in the project, and you should set the toc attribute to no on the topicref element. Otherwise, make sure the HTML file was included in the CHM; if it was not, you will need to place it in the correct location with your other output files and recompile.|
|DOTX049I|Info|References to non-DITA files are ignored by the PDF, ODT, and RTF transformations.|The PDF, ODT, and RTF output processes cannot automatically convert non-DITA content into DITA to merge it with the rest of your content. The referenced items are ignored.|
|DOTX050W|Warning|The default ID 'org.sample.help.doc' is used for the Eclipse plug-in. To use your own plug-in ID, specify it using the @id attribute on the map.|Eclipse requires that an ID be specified when creating an Eclipse Help project; the toolkit expects to locate that ID on the root element of your input map.|
|DOTX052W|Warning|No string named '`%1`' was found when creating generated text; using the value '`%1`' in the output.|The toolkit is attempting to add generated text, such as the string “Related information” that appears above links. The requested string could not be found in any language. Your output may contain a meaningful string, or it may contain a code that was intended to map to a string. This likely indicates an error in a plug-in or XSL override; either the string was requested incorrectly, or you will need to provide a mapping for the string in all of the languages you require.|
|DOTX053E|Error|A element that references another map indirectly includes itself, which results in an infinite loop. The original map reference is to '`%1`'.|This will occur if a map references another map, and then that second map (or another further nested map) references the original map. Correct the chain of map references to remove circular references.|
|DOTX054W|Warning|Conflict text style is applied on the current element based on DITAVAL flagging rules. Check the DITAVAL and DITA source files to make sure there is no style conflict on the element that needs to be flagged.|This will occur when a DITAVAL file contains multiple styling rules that apply to the same element.|
|DOTX055W|Warning|A customized stylesheet uses the deprecated 'flagit' template. Conditional processing is no longer supported using this template. Update the stylesheet to use the 'start-flagit' template instead of the 'flagit' template.|The `flagit` named template was deprecated in DITA-OT version 1.4, when the OASIS standard formalized the DITAVAL syntax. The template was removed in DITA-OT 1.6. Any stylesheets that use this template must be updated.|
|DOTX056W|Warning|The '`%1`' resource is not available to resolve link information.|The build attempted to access the specified file to retrieve a title or short description, but the file could not be found. If the file exists, it is possible that a DITAVAL file was used to remove the file’s contents from the build. Another possibility is that the file is located outside of the scope of the main input directory, and was not available because the onlytopic.in.map parameter was specified. Be aware that the path information above may not match the link in your topic.|
|DOTX057W|Warning|The link or cross reference target '`%1`' cannot be found, which may cause errors in the output.|The link appears to use valid syntax to reference a DITA element, but that element cannot be found. Check that the element exists, and is not removed from the build by DITAVAL filtering.|
|DOTX058W|Warning|No glossary entry found for the '`%1`' key on the <`%2`> element. Check display text and hover text for terms and abbreviations.|Processing for terms, acronyms, or abbreviated forms associates the key from the element’s keyref attribute with a glossary entry topic. This message appears if the key is defined, but not associated with a glossentry element. The process will try to use the best available fallback (usually the title of the referenced topic).|
|DOTX060W|Warning|The '`%1`' key is used in an <abbreviated-form> element, but the key is not associated with a glossary entry. Abbreviated-form should ONLY be used to reference a glossary entry.|Processing for abbreviated form elements associates the key from the element’s keyref attribute with a glossary entry topic. This message appears if the key is defined, but not associated with a glossentry element. This element is only supported with keys that are associated with glossary topics; the element will not generate any output. Correct the reference, or use a different element to reference your topic.|
|DOTX061W|Warning|The @href attribute value '`%1`' contains a fragment identifier, but it does not reference a topic element. The @href attribute on a <topicref> element should only reference topic-level elements.|According to the DITA specification, references from maps should either point to DITA maps, DITA topics, or non-DITA resources. References below the topic level should only be made via xref cross references within topics. For details, see the href attribute description in the topicref element definition.|
|DOTX062I|Info|It appears that this document uses constraints, but the conref processor cannot validate that the target of a conref is valid. To enable constraint checking, upgrade to an XSLT 2.0 processor.| |
|DOTX063W|Warning|The DITA document '`%1`' is linked to from the content, but not referenced by a <topicref> element in the map. Include the topic in the map to avoid a broken link.|This message appears when generating PDF or ODT output that includes a link to a local topic, but the referenced topic is not part of the map itself. This will result in a broken link. You should include the topic in your map or remove the link from the build.|
|DOTX064W|Warning|The @copy-to attribute value '`%1`' uses the name of a resource that already exists, so this attribute is ignored.|Make sure that all copy-to attributes define unique names.|
|DOTX065W|Warning|Two unique source files each specify a @copy-to attribute value '`%2`', which results in a collision. Ignoring the @copy-to value associated with the @href value '`%1`'.|Two different topics are copied to the same location using copy-to attributes. To prevent data loss, only the first instance will be applied. To create multiple copies, make sure that all copy-to attributes define unique names.|
|DOTX066W|Warning|The '`%1`' template is deprecated. Remove references to this template from the custom XSLT or plug-ins.|This message indicates that your custom XSLT or plug-ins rely on templates that will be removed in an upcoming release. Typically this occurs when a named template has been converted to a mode template; any code that uses the deprecated template should be updated.|
|DOTX067E|Error|No string named '`%1`' was found for language '`%2`'. Add a mapping for the string '`%1`'.|This PDF build uses generated text, such as the phrase “Related information” (which is generated above many link groups). The toolkit was unable to locate the string `%1` for your specified language, so the text will appear in the default language. This generally indicates that the toolkit’s strings need to be updated to support your language, or that your language setting is incorrect.|
|DOTX068W|Warning|A <topicref> element that references a map contains child <topicref> elements. Ignoring child topic references.| |
|DOTX069W|Warning|The '`%1`' template mode is deprecated. Remove references to this template mode from custom XSLT or plug-ins.| |
|DOTX070W|Warning|The '`%1`' target is deprecated. Remove references to this target from custom Ant files.| |
|DOTX071E|Error|Unable to find conref range end element with ID '`%1`'.| |
|DOTX071W|Warning|The '`%1`' parameter on the '`%2`' template is deprecated. Use the '`%3`' parameter instead.| |
|DOTX072I|Info|Ignoring navtitle within topicgroup.||
|DOTX073I|Info|Removing broken link to '`%1`'.| |
|DOTX074W|Warning|No formatting defined for unknown @class attribute value '`%1`'.| |
|DOTX075W|Warning|A content reference in a constrained document type is pulling content from an unconstrained document type. Resolving this reference may result in content that violates one of the document constraints in '`%1`'.| |
|DOTX076E|Error|A content reference in a constrained document type cannot be resolved because it would violate one of the document constraints '`%1`'. The current constrained document may only reuse content from documents with equivalent constraints.| |
|DOTX077I|Info|Resolving content references results in duplicate ID '`%1`'. Rewriting resolved version to '`%2`'.| |
|INDX001I|Info|Index entry '`%1`' will be sorted under the "Special characters" heading.| |
|INDX002E|Error|The PDF indexing process could not find the proper sort location for '`%1`', so the term has been dropped from the index.| |
|INDX003E|Error|The build failed due to problems encountered when sorting the PDF index.| |
|PDFJ001E|Error|The PDF indexing process cannot find the proper sort location for '`%1`', so the term has been dropped from the index.| |
|PDFJ002E|Error|The build failed due to problems encountered when sorting the PDF index. Address any messages located earlier in the log.|The PDF index process relies on pre-defined letter headings when sorting terms. The specified term does not begin with a character that can be mapped to an existing heading. Typically this term would be placed in a “Special characters” group, but the current language did not specify such a group when setting up the index sort process.|
|PDFJ003I|Info|Index entry '`%1`' will be sorted under the 'Special characters' heading.|The PDF index process relies on pre-defined letter headings when sorting terms. The specified term does not begin with a character that can be mapped to an existing heading, so it has been placed under a heading for terms that begin with special characters such as punctuation. If this term should be sorted under a new or existing letter heading, open an issue in the DITA-OT GitHub issues tracker to correct the sort.|
|PDFX001W|Warning|An index term range is specified with a @start attribute value of '`%1`', but there is no matching @end attribute. To end the range, add an index term in a valid location with the @end attribute set to '`%1`'.| |
|PDFX002W|Warning|There are multiple index terms specified with a @start attribute value of '`%1`', but there is only one term to end this range, or the ranges for this term overlap. Make sure that each term with this start value has a matching end value, and that the specified ranges for this value do not overlap.| |
|PDFX003W|Warning|Multiple index entries close the index range '`%1`'. Make sure that each index term with a @start attribute value of '`%1`' has only one matching term with a corresponding @end attribute value.| |
|PDFX004F|Error|Found a topic reference with an empty @href attribute value. Please specify a target or remove the @href attribute.| |
|PDFX005F|Error|The '`%1`' topic reference cannot be found. Please correct the @href attribute value, or set the @scope or @format attribute if the target is not a local DITA topic.| |
|PDFX007W|Warning|Found an index term with @end attribute value '`%1`', but no start term was found for this entry.| |
|PDFX008W|Warning|Font definition not found for the logical name or alias '`%1`'.| |
|PDFX009E|Error|Attribute set reflection cannot handle the XSLT element <`%1`>.| |
|PDFX011E|Error|The index term '`%2`' uses both an <index-see> element and an <`%1`> element. Convert the <index-see> element to <index-see-also>.|Found an index-see element as a child of a term that also exists as a standalone index term, or as a term that also uses index-see-also. When using index-see with an index term, that term should not be used to create page references and should not reference additional terms. Treating the index-see as index-see-also.|
|PDFX012E|Error|Found a table row with more entries than allowed. Check the number of columns in the table.| |
|PDFX013F|Fatal|The PDF file '`%1`' cannot be generated.| |
|XEPJ001W|Warning|`%1`| |
|XEPJ002E|Error|`%1`| |
|XEPJ003E|Error|`%1`| |
### Other error messages
*In addition to error messages that DITA Open Toolkit generates, you might also encounter error messages generated by Java or other tools.*
#### Out of Memory error
In some cases, you might receive a message stating the build has failed due to an Out of Memory error. Try the following approaches to resolve the problem:
1. Increase the memory available to Java.
2. Reduce memory consumption by setting the generate-debug-attributes option to `false`. This option is set in the `lib/configuration.properties` file. This will disable debug attribute generation (used to trace DITA-OT error messages back to source files) and will reduce memory consumption.
3. Set `dita.preprocess.reloadstylesheet` Ant property to `true`. This will allow the XSLT processor to release memory when converting multiple files.
4. Run the transformation again.
#### UnsupportedClassVersionError
If you receive a `java.lang.UnsupportedClassVersionError` error message with an `Unsupported major.minor version` and a list of Java classes, make sure your system meets the minimum Java requirements as listed in the Release Notes and installation instructions.
#### Unable to locate tools.jar
If a Java Runtime Environment (JRE) is used when building output via Ant, the Unable to locate tools.jar error may appear. This message is safe to ignore, since DITA-OT does not rely on any of the functions in this library. If a Java Development Kit (JDK) is also installed, setting the `JAVA_HOME` environment variable to the location of the JDK will prevent this message from appearing.
### Accessing help for the dita command
*You can access a list of subcommands and supported parameters for the `dita` command by passing the `--help` option on the command line.*
1. Open a command prompt or terminal session.
2. Issue the following command: `dita` `--help`
3. For details on the arguments and options available for each subcommand, pass the `--help` option after the subcommand name. For example: `dita install` `--help`.
A brief usage summary appears in the command-line window, along with a list of subcommands, arguments, and options.
### Increasing Java memory allocation
*If you are working with large documents with extensive metadata or key references, you will need to increase the memory allocation for the Java process. You can do this from the command-line prompt for a specific session, or you can increase the value of the `ANT_OPTS` environment variable.*
- To change the value for a specific session, from the command prompt, issue the following command: Platform Command Linux or macOS  `export ANT_OPTS=$ANT_OPTS -Xmx1024M` Windows `set ANT_OPTS=%ANT_OPTS% -Xmx1024M` This increases the JVM memory allocation to 1024 megabytes. The amount of memory which can be allocated is limited by available system memory and the operating system.
- To persistently change the value, change the value allocated to the `ANT_OPTS` environment variable on your system.
### Speeding up builds
*Several configuration changes can significantly reduce DITA-OT processing time.*
#### Disable debug attribute generation
The `generate-debug-attributes` parameter determines whether debugging attributes are generated in the temporary files. By changing the value to `false`, DITA-OT will no longer generate the xtrf and xtrc debug attributes. This will make it more difficult to track down the source file location from which a given issue may have originated, but it will reduce the size of the temporary files. As a result, XML parsing will take less time and overall processing time will be reduced.
#### Use a fast disk for the temporary directory
DITA-OT keeps topic and map files as separate files and processes each file multiple times during pre-processing. Thus reading from disk, parsing XML, serializing XML, and writing to disk makes processing quite I/O intensive. Use either an SSD or a RAM disk for temporary files, and never use a temporary directory that is not located on the same machine as where the processing takes place.
#### Enable parallel processing
As of DITA-OT 3.6, pre-processing module code can be run in parallel by setting the `parallel` parameter to true. The performance benefits this option provides depend heavily on the source file set, the DITA features used in the project, and the computer doing the processing, but under the right circumstances, you may see notable improvements when this option is enabled.
#### Enable in-memory processing
As of DITA-OT 3.6, the Cache Store can be activated by setting the `store-type` parameter to memory. In-memory processing provides performance advantages in I/O bound environments such as cloud computing platforms, where processing time depends primarily on how long it takes to read and write temporary files. For more information, see Store API – Processing in memory.
#### Reuse the JVM instance
For all but large source sets, the Java virtual machine (JVM) will not have enough time to warm-up. By reusing the same JVM instance, the first few DITA-OT conversions will be “normal”, but when the Just-In-Time (JIT) compiler starts to kick in, the performance increase may be 2-10 fold. This is especially noticeable with smaller source sets, as much of the DITA-OT processing is I/O intensive.
> **[TIP]** The Gradle Daemon uses this mechanism (along with incremental builds) to reduce processing time. You can run DITA-OT with these features via the DITA-OT Gradle Plugin.
#### Use the latest Java version
DITA-OT 2.0 to 2.3 require Java 7, and DITA-OT 2.4 and newer require Java 8. However, using a newer version of Java may further reduce processing time, depending on your operating system.
#### Re-enable Java file caching
As of Java 12, the file canonicalization cache is no longer enabled by default (see JDK-8207005). On Windows, this results in significantly longer build times, and slight increases on Linux. To re-enable file caching, add `-Dsun.io.useCanonCaches=true` to the Java invocation command in the `dita.bat` and `ant.bat` wrapper scripts.
> **[NOTE]** As of DITA-OT 3.7.3, this system property is set by default in the bundled wrapper scripts.
### Configuring proxies
*Certain commands, for example, the `dita install` command, use a network connection to install plug-ins from the configured registry or process remote referenced resources. In environments where an HTTP proxy is used to establish a network connection, you can provide the proxy configuration via the `ANT_OPTS` environment variable.*
- To configure the proxy for a specific session, from the command prompt, issue the following command: Platform Command Linux or macOS  export ANT_OPTS="-Dhttp.proxySet=true \ -Dhttps.proxyHost=`<HTTPS proxy IP address>` \ -Dhttp.proxyHost=`<HTTP proxy IP address>` \ -Dhttp.proxyPort=`<HTTP proxy port>` \ -Dhttps.proxyPort=`<HTTPS proxy port>`" Windows set ANT_OPTS=%ANT_OPTS% -Dhttp.proxySet=true ^ -Dhttps.proxyHost=`<HTTPS proxy IP address>` ^ -Dhttp.proxyHost=`<HTTP proxy IP address>` ^ -Dhttp.proxyPort=`<HTTP proxy port>` ^ -Dhttps.proxyPort=`<HTTPS proxy port>`
- To persistently change the value, change the value allocated to the `ANT_OPTS` environment variable on your system.
```
dita install <plug-in>
```
## Footnotes
[^1]: Homebrew’s default installation location depends on the operating system architecture: `/usr/local` on macOS Intel `/opt/homebrew` on macOS ARM `/home/linuxbrew/.linuxbrew` on Linux
