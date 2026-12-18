## DITA Open Toolkit Reference &amp; Parameters 4.4

## Contents

| Part I: Configuring................................................................                                                                                                                                                   |   7 |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| Chapter 1: DITA command arguments...........................                                                                                                                                                                          |   9 |
| Chapter 2: DITA-OT parameters...................................                                                                                                                                                                      |  17 |
| Common................................................................................................................18                                                                                                              |     |
| PDF.......................................................................................................................                                                                                                            |  24 |
| HTML-based output.............................................................................................                                                                                                                        |  26 |
| HTML5..................................................................................................................29                                                                                                             |     |
| XHTML..................................................................................................................32                                                                                                             |     |
| HTML Help...........................................................................................................32                                                                                                                |     |
| Eclipse Help.........................................................................................................                                                                                                                 |  33 |
| Other.....................................................................................................................34                                                                                                          |     |
| Chapter 3: Configuration properties.............................35                                                                                                                                                                    |     |
| .ditaotrc.............................................................................................................36                                                                                                              |     |
| local.properties................................................................................................36                                                                                                                    |     |
| plugin.properties..............................................................................................37                                                                                                                     |     |
| configuration.properties................................................................................                                                                                                                              |  37 |
| Internal Ant properties........................................................................................                                                                                                                       |  39 |
| Chapter 4: Customizing HTML.....................................                                                                                                                                                                      |  41 |
| Setting HTML parameters...................................................................................                                                                                                                            |  42 |
| Adding navigation.......................................................................................42                                                                                                                            |     |
| Adding custom CSS....................................................................................                                                                                                                                 |  43 |
| Headers and footers...................................................................................                                                                                                                                |  43 |
| Handling content outside the map directory.............................................                                                                                                                                               |  44 |
| Using a properties file.........................................................................................                                                                                                                      |  45 |
| Chapter 5: Customizing PDF.........................................47                                                                                                                                                                 |     |
| Customization approaches...................................................................................                                                                                                                           |  48 |
| Generating revision bars......................................................................................49 PDF themes.......................................................................................................... |  50 |
| Page settings...............................................................................................51                                                                                                                        |     |
| Header and footer......................................................................................                                                                                                                               |  51 |
| Styles...........................................................................................................56                                                                                                                   |     |
| Variables......................................................................................................62                                                                                                                     |     |
| Extending themes.......................................................................................                                                                                                                               |  63 |
| Syntactic sugar...........................................................................................                                                                                                                            |  63 |
| Examples.....................................................................................................                                                                                                                         |     |
|                                                                                                                                                                                                                                       |  64 |

Part II: Reference................................................................69

| Chapter 6: DITA-OT architecture..................................71                                                                                                                                                             |                                                                                        |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| Processing structure............................................................................................                                                                                                                | 72                                                                                     |
| Map-first pre-processing......................................................................................                                                                                                                  | 72                                                                                     |
| Processing modules..............................................................................................75                                                                                                              |                                                                                        |
| Processing order..................................................................................................                                                                                                              | 75                                                                                     |
| Store                                                                                                                                                                                                                           | 76                                                                                     |
| API.............................................................................................................. Pre-processing modules....................................................................................... | 77                                                                                     |
| Generate lists (gen-list)...........................................................................77                                                                                                                          |                                                                                        |
| Debug and filter (debug-filter)...............................................................                                                                                                                                  | 78                                                                                     |
| Resolve map references (mapref)..............................................................                                                                                                                                   | 79                                                                                     |
| Branch filtering (branch-filter)..............................................................                                                                                                                                  | 79                                                                                     |
| Resolve key references (keyref)................................................................79                                                                                                                               |                                                                                        |
| Copy topics (copy-to)................................................................................                                                                                                                           | 79                                                                                     |
| Conref push (conrefpush)..........................................................................79                                                                                                                            |                                                                                        |
| Resolve content references                                                                                                                                                                                                      | 79                                                                                     |
| (conref)......................................................... Filter conditional content (profile)..........................................................                                                                | 80                                                                                     |
| Resolve topic fragments and code references (topic-fragment)..............80                                                                                                                                                    |                                                                                        |
| Chunk topics (chunk)..................................................................................81                                                                                                                        |                                                                                        |
| Move metadata (move-meta-entries) and pull content into maps (mappull)................................................................................................                                                          | 81                                                                                     |
| Map-based linking (maplink)......................................................................81                                                                                                                             |                                                                                        |
| Pull content into topics (topicpull)..........................................................82                                                                                                                                |                                                                                        |
| Flagging (flag-module)..............................................................................82                                                                                                                          |                                                                                        |
| Map cleanup (clean-map)...........................................................................86                                                                                                                            |                                                                                        |
| Copy related files (copy-files).................................................................                                                                                                                                | 86                                                                                     |
| HTML-based processing modules........................................................................86 Common HTML-based processing..............................................................86                            |                                                                                        |
| XHTML processing.....................................................................................                                                                                                                           | 86                                                                                     |
| HTML5 processing......................................................................................86                                                                                                                        |                                                                                        |
| Eclipse help processing..............................................................................87                                                                                                                         |                                                                                        |
| HTML Help processing...............................................................................87                                                                                                                           |                                                                                        |
| PDF processing modules......................................................................................88                                                                                                                  |                                                                                        |
| History of the PDF                                                                                                                                                                                                              | transformation.............................................................89          |
| Chapter 7: DITA specification support.........................                                                                                                                                                                  | 91                                                                                     |
| DITA 1.2 support..................................................................................................92                                                                                                            |                                                                                        |
| DITA 1.3 support..................................................................................................92                                                                                                            |                                                                                        |
| DITA 2.0 preview.................................................................................................                                                                                                               | 93                                                                                     |
| Implementation-dependent                                                                                                                                                                                                        | features.................................................................... 97        |
| Codeblock extensions...........................................................................................99                                                                                                               |                                                                                        |
| DITA features in docs........................................................................................                                                                                                                   | 102                                                                                    |
| Chapter 8: Extension points.......................................                                                                                                                                                              | 105                                                                                    |
| All extension points............................................................................................107                                                                                                             |                                                                                        |
| General extension points...................................................................................                                                                                                                     | 113                                                                                    |
| Pre-processing extension points........................................................................                                                                                                                         | 114                                                                                    |
| XSLT-import extension points............................................................................                                                                                                                        | 115                                                                                    |
| XSLT-parameter extension points......................................................................                                                                                                                           | 117                                                                                    |
| Version and support                                                                                                                                                                                                             | information....................................................................... 118 |
| Plug-in extension points.....................................................................................119                                                                                                                |                                                                                        |
| Common processing..................................................................................119 PDF............................................................................................................122       |                                                                                        |

| HTML-based output..................................................................................122                  |                                                                                                    |
|-------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|
| HTML5......................................................................................................             | 123                                                                                                |
| HTML Help...............................................................................................                | 123                                                                                                |
| Eclipse Help..............................................................................................123           |                                                                                                    |
| Markdown.................................................................................................               | 124                                                                                                |
| Validate......................................................................................................124       |                                                                                                    |
| Chapter 9: Markdown formats....................................125                                                      | Chapter 9: Markdown formats....................................125                                 |
| Markdown DITA syntax......................................................................................126           |                                                                                                    |
| Common                                                                                                                  | syntax.........................................................................................131 |
| MDITA syntax.....................................................................................................135    |                                                                                                    |
| Common syntax.........................................................................................137               |                                                                                                    |
| Format comparison............................................................................................           | 141                                                                                                |
| Markdown schemas............................................................................................142         |                                                                                                    |
| Custom schemas.................................................................................................143      |                                                                                                    |
| Chapter 10: License.................................................... 147                                             | Chapter 10: License.................................................... 147                        |
| Third-party software...........................................................................................148      |                                                                                                    |
| Chapter 11: Resources................................................ 149                                               | Chapter 11: Resources................................................ 149                          |
| Web-based resources..........................................................................................150        |                                                                                                    |
| Books.................................................................................................................. | 150                                                                                                |

Glossary.............................................................................................................. 151

## Part I

## Configuring DITA-OT

## Topics:

- Arguments and options for the dita command
- DITA-OT parameters
- Configuration properties
- Customizing HTML output
- Customizing PDF output

You can adjust DITA Open Toolkit behavior via dita command arguments and options, parameter settings, and configuration properties.

## Related information

## [Parameters annotations for DITA-OT plugins](https://www.oxygenxml.com/events/2015/dita-ot_day.html#Parameters_Annotations_For_DITA_OT_Plugins)

Each DITA-OT plugin provides a set of parameters that can be configured to customize the publishing process. As these need to be made available to users it is important to have an automated way of discovering these parameters and additional information about them - what they represent, what values are possible, etc. DITA-OT makes this possible by allowing parameters to be annotated.

## Chapter 1

## Arguments and options for the dita command

The dita command takes mandatory arguments to process DITA content. Subcommands can be used to manage plugins, or print information about the current configuration. A series of options are available to modify the command behavior or specify additional configuration parameters.

## Usage

To convert content from one format to another, specify the file to transform and the desired output format. If necessary, you can set additional configuration parameters with options.

```
dita --input = file --format = name [ options ]
```

dita --project = file [ options ]

Note: Most dita command options support several syntax alternatives. All options can be specified with a GNU-style option keyword preceded by two hyphens. In many cases, Unix-style single-letter options (preceded by a single hyphen) are also available for brevity and backwards compatibility.

The dita command also supports a series of subcommands that can be used to manage plug-ins, or print information about the current configuration or version.

```
dita deliverables file dita init template [ --output = dir ] [ options ] dita install [{ ID URL file }] dita plugins dita transtypes dita uninstall ID dita validate --input = file [ options ] dita version
```

## Arguments

Each transformation requires you to specify at least the file to transform and the desired output format.

- --input=file
- -i file

Specifies the main file for your documentation project.

This argument corresponds to the common parameter args.input on page 19.

Typically this is a DITA map, however it also can be a DITA topic if you want to transform a single DITA file. The path can be absolute, relative to args.input.dir, or relative to the current directory if args.input.dir is not defined.

- --format=name
- -f name

Specifies the output format (transformation type). This argument corresponds to the common parameter transtype on page 23. To list the formats that are currently available in your environment, use dita transtypes.

You can create plug-ins to add new output formats; by default, the following values

are available: · dita · eclipsehelp · html5 · htmlhelp · markdown, markdown\_gitbook, and markdown\_github · pdf · xhtml Tip: See Output formats for sample

command line syntax and more information on each transformation.

## --project=file

Publish a project file with multiple deliverables. You can add the --deliverable option to specify a single deliverable in the project.

For more information, see Publishing with project files.

## Subcommands deliverables file

Show a list of the available deliverables in the specified project file.

## init template

Initialize a project with files from the specified template. The folder hierarchy in the template will be copied to the current working directory by default. To write the files to a different location, add the --output option and

## init --list

specify the desired path. The directory will be created if it doesn't exist. If any of the template files are already present, an error will appear.

Show a list of the available project templates.

The entries in this list may be passed as arguments to the init subcommand.

## install { ID | URL | file }

Install a single plug-in ID from the registry at dita-ot.org/plugins (or a local registry), from a remote URL, or a local ZIP file.

Note: The --force option can be passed as an additional option to the installation subcommand to force-install an existing plug-in: dita install plug-in-zip --force.

Tip: The dita install command uses a network connection to install plugins from the configured registry or process remote referenced resources. In environments where an HTTP proxy is used to establish a network connection, you can provide the proxy configuration via the ANT\_OPTS environment variable. For more information, see Configuring proxies.

If no ID, URL, or file argument is provided, the installation process reloads the current set of plugins from the plugins directory (or any custom locations defined via the pluginsdir property in the configuration.properties file in the config directory). This approach can be used to add or remove multiple plug-ins at once, or any individual plug-ins you have already copied to (or removed from) the plug-in directories. Any plug-ins added or removed in the process will be listed by their plug-in ID.

Show a list of the currently installed plugins.

Show a list of the available output formats (transformation types).

The entries in this list may be passed as values to the --format argument.

## install

## plugins

## transtypes

## uninstall ID

validate

version

## Options

- --debug

-d

## --filter=files

Remove the plug-in with the specified ID.

For a list of the currently installed plug-in IDs, use dita plugins.

<!-- image -->

Attention: The uninstall subcommand also removes the corresponding plug-in directory from the plugins folder.

Validate input file. No output is generated.

Print version information and exit.

Debug logging prints considerably more additional information. The debug log includes all information from the verbose log, plus details on Java classes, additional Ant properties and overrides, preprocessing filters, parameters, and stages, and the complete build sequence. Debug logging requires additional resources and can slow down the build process, so it should only be enabled when further details are required to diagnose problems.

Specifies filter file(s) used to include, exclude, or flag content. Relative paths are resolved against the current directory and internally converted to absolute paths.

## Note:

To specify multiple filter files, use the system path separator character to delimit individual file paths (semicolon ';' on Windows, and colon ':' on macOS and Linux) and wrap the value in quotes:

--

filter="filter1.ditaval;filter2.ditaval;filter3.d

As of DITA-OT 3.6, the --filter option can also be passed multiple times:

--filter=filter1.ditaval -- filter=filter2.ditaval -- filter=filter3.ditaval

- --help
- -h

Print a list of available arguments, options, and subcommands.

- --logfile=file
- -l file

Write logging messages to a file.

Note: If processing is successful, nothing is written to the log, so the file will be empty if there are no errors or warnings. To include informational messages in the log, add the --verbose option (or -v).

- --logger=json

Generate a structured log in JSON format. Each log message generates a JSON object on its own line. JSON logging

disables colored output.

If log is written to a file with --logfile, the log will be generated as a JSON array where each log message is a JSON object as an array item.

DITAVAL files are evaluated in the order specified, so conditions specified in the first file take precedence over matching conditions specified in later files, just as conditions at the start of a DITAVAL document take precedence over matching conditions later in the same document.

- --no-color

By default, DITA-OT prints certain log messages to the console in color. In terminal environments that do not support colored output, the ANSI color escape codes will be shown instead. To deactivate colored output, pass the --nocolor option to the dita command, or set the TERM=dumb or NO\_COLOR environment variables.

- --output=dir
- -o dir

Specifies the path of the output directory; the path can be absolute or relative to the

current directory.

This option corresponds to the common parameter output.dir on page 22.

By default, the output is written to the out subdirectory of the current directory.

- --parameter=value

## -Dparameter=value

Specify a value for a DITA-OT or Ant build parameter.

The GNU-style --parameter=value form is only available for parameters that are configured in the plug-in configuration file; the Java-style -D form can also be used to specify additional non-configured parameters or set system properties.

Parameters not implemented by the specified transformation type or referenced in a .properties file are ignored.

Tip: If you are building in different environments where the location of the input files is not consistent, set args.input.dir with the dita command and reference its value with ${args.input.dir} in your .properties file.

## --propertyfile=file

Use build parameters defined in the

referenced .properties file.

Build parameters specified on the command line override those set in the .properties file.

Repeat the transformation N number of times.

This option can be used by plug-in developers to measure performance. To run a conversion five times, for example, use --repeat=5. The duration of each execution will appear in the console when the final transformation is complete.

$ dita --input=path/to/ sample.ditamap --format=html5 \ --repeat=5 1 11281ms 2 4132ms 3 3690ms 4 4337ms 5 3634ms

## --resource=file

- -r file

Specifies resource files.

This argument corresponds to the common parameter args.resources on page 19.

## --repeat=N

Resource files can be used to convert partial documentation sets by processing input with additional information.

For example, to process a single topic file with a map that contains key definitions, use a command like this:

dita --input=topic.dita -- resource=keys.ditamap -- format=html5

To convert a chapter map to HTML5 and insert related links from relationship tables in a separate map, use:

dita --input=chapter.ditamap -- resource=reltables.ditamap -- format=html5

## --stacktrace

When processing fails on an error condition, Java stack trace is printed for debugging. Only applies when --verbose or --debug options are set.

## --temp=dir

- -t dir

Specifies the location of the temporary directory.

This option corresponds to the common parameter dita.temp.dir on page 21.

The temporary directory is where DITAOT writes intermediate files that are generated during the transformation process.

## --theme=file

Publish PDF output with a theme configuration file.

For more information, see PDF themes on page 50.

Verbose logging prints additional information to the console, including directory settings, effective values for Ant properties, input/output files, and informational messages to assist in troubleshooting.

## --verbose

-v

## Chapter 2

## DITA-OT parameters

## Topics:

- Common parameters
- PDF parameters
- HTML-based output parameters
- HTML5 parameters
- XHTML parameters
- Microsoft Compiled HTML Help parameters
- Eclipse Help parameters
- Other parameters

Certain parameters apply to all DITA-OT transformations. Other parameters are common to the HTML-based transformations. Some parameters apply only to specific transformation types. These parameters can be passed as options to the dita command using the --parameter=value syntax or included in build scripts as Ant properties.

If your toolkit installation includes custom plug-ins that define additional parameters, you can add entries to the following topics by rebuilding the DITA-OT documentation.

## Related tasks

Rebuilding the DITA-OT documentation

## Common parameters

Certain parameters apply to all transformations that DITA Open Toolkit supports.

## args.debug

## args.draft

Specifies whether debugging information is included in the log. The allowed values are yes and no; the default value is no.

Specifies whether the content of &lt;draft-comment&gt; and &lt;required-cleanup&gt; elements is included in the output. The allowed values are yes and no; the default value is no.

Corresponds to the XSLT parameter DRAFT in most XSLT modules.

Tip: For PDF output, setting the args.draft parameter to yes causes the contents of the &lt;titlealts&gt; element to be rendered below the title.

## args.figurelink.style

Specifies how cross references to figures are styled in output. The allowed values are NUMBER, TITLE, and NUMTITLE.

Specifying NUMBER results in "Figure 5"; specifying TITLE results in the title of the figure. Corresponds to the XSLT parameter FIGURELINK.

Note: Support for PDF was added in DITA-OT 2.0. By default PDF uses the value NUMTITLE, which is not supported for other transformation types; this results in "Figure 5. Title".

Specifies filter file(s) used to include, exclude, or flag content. Relative paths are resolved against the DITA-OT base directory (for backwards compatibility) and internally converted to absolute paths.

## Note:

To specify multiple filter files, use the system path separator character to delimit individual file paths (semicolon ';' on Windows, and colon ':' on macOS and Linux) and wrap the value in quotes:

--args.filter="filter1.ditaval;filter2.ditaval;filter3.ditaval"

DITAVAL files are evaluated in the order specified, so conditions specified in the first file take precedence over matching conditions specified in later files, just as conditions at the start of a DITAVAL document take precedence over matching conditions later in the same document.

## args.gen.task.lbl

Specifies whether to generate headings for sections within task topics. The allowed values are YES and NO.

Corresponds to the XSLT parameter GENERATE-TASK-LABELS.

## args.grammar.cache

Specifies whether the grammar-caching feature of the XML parser is used. The allowed values are yes and no; the default value is yes.

Note: This option dramatically speeds up processing time. However, there is a known problem with using this feature for documents that use XML entities.

## args.filter

## args.input

If your build fails with parser errors about entity resolution, set this parameter to no.

Specifies the main file for your documentation project.

This parameter corresponds to the command-line argument --input.

Typically this is a DITA map, however it also can be a DITA topic if you want to transform a single DITA file. The path can be absolute, relative to args.input.dir, or relative to the current directory if args.input.dir is not defined.

## args.input.dir

Specifies the base directory for your documentation project.

## args.output.base

Specifies the name of the output file without file extension.

## args.rellinks

Specifies which related links to include in the output. The following values are supported:

- none - No links are included.
- all - All links are included.
- noparent - Ancestor and parent links are not included.
- nofamily - Parent, ancestor, child, descendant, sibling, next, previous, and cousin links are not included.

For PDF output, the default value is nofamily. Other formats include all link roles except ancestor links.

Tip: For more precise control over related links output, set the internal Ant property include.rellinks and specify which link roles to include.

## args.resources

Specifies resource files.

This parameter corresponds to the command-line option --resource.

Resource files can be used to convert partial documentation sets by processing input with additional information.

For example, to process a single topic file with a map that contains key definitions, use a command like this:

```
dita --input=topic.dita --format=html5 -- args.resources=keys.ditamap
```

To convert a chapter map to HTML5 and insert related links from relationship tables in a separate map, use:

```
dita --input=chapter.ditamap --format=html5 -- args.resources=reltables.ditamap
```

## args.tablelink.style

Specifies how cross references to tables are styled. The allowed values are NUMBER, TITLE, and NUMTITLE.

Specifying NUMBER results in "Table 5"; specifying TITLE results in the title of the table. Corresponds to the XSLT parameter TABLELINK.

Note: Support for PDF was added in DITA-OT 2.0. By default PDF uses the value NUMTITLE, which is not supported for other transformation types; this results in "Table 5. Title".

## build-step.branch-filter

Run process branch-filter The allowed values are true and false; the default value is true.

## build-step.chunk

Run process chunk The allowed values are true and false; the default value is true.

## build-step.clean-preprocess

Run process clean-preprocess The allowed values are true and false; the default value is true.

## build-step.clean-temp

Run process clean-temp The allowed values are true and false; the default value is true.

## build-step.coderef

Run process coderef The allowed values are true and false; the default value is true.

## build-step.conref

Run process conref The allowed values are true and false; the default value is true.

## build-step.copy-flag

Run process copy-flag The allowed values are true and false; the default value is true.

## build-step.copy-html

Run process copy-html The allowed values are true and false; the default value is true.

## build-step.copy-image

Run process copy-image The allowed values are true and false; the default value is true.

## build-step.keyref

Run process keyref The allowed values are true and false; the default value is true.

## build-step.map-profile

Run process map-profile The allowed values are true and false; the default value is true.

## build-step.maplink

Run process maplink The allowed values are true and false; the default value is true.

## build-step.mapref

Run process mapref The allowed values are true and false; the default value is true.

## build-step.move-meta-entries

Run process move-meta-entries The allowed values are true and false; the default value is true.

## build-step.normalize-codeblock

Run process normalize-codeblock The allowed values are true and false; the default value is true.

## build-step.profile

Run process profile The allowed values are true and false; the default value is false.

## build-step.topic-profile

Run process topic-profile The allowed values are true and false; the default value is false.

## build-step.topicpull

Run process topicpull The allowed values are true and false; the default value is true.

## clean.temp

Specifies whether DITA-OT deletes the files in the temporary directory after it finishes a build. The allowed values are yes and no; the default value is yes.

## conserve-memory

Conserve memory at the expense of processing speed. The allowed values are true and false; the default value is false.

## default.language

Specifies the language that is used if the input file does not have the @xml:lang attribute set on the root element. By default, this is set to en. The allowed values are those that are defined in IETF BCP 47, Tags for Identifying Languages.

## dita.dir

Specifies where DITA-OT is installed.

## dita.input.valfile

Specifies a filter file to be used to include, exclude, or flag content. Notice: This parameter is deprecated; use args.filter instead.

## dita.temp.dir

Specifies the location of the temporary directory. This parameter corresponds to the command-line option --temp. The temporary directory is where DITA-OT writes intermediate files that are

generated during the transformation process.

Specifies whether filtering is done before all other processing, or after key and conref processing. The allowed values are early and late; the default value is early.

Note: Changing the filtering stage may produce different results for the same initial data set and filtering conditions.

## force-unique

Generate copy-to attributes to duplicate topicref elements. The allowed values are true and false; the default value is false.

Setting this to true ensures that unique output files are created for each instance of a resource when a map contains multiple references to a single topic.

## generate-debug-attributes

## filter-stage

Specifies whether the @xtrf and @xtrc debugging attributes are generated in the temporary files. The following values are supported:

- true (default) - Enables generation of debugging attributes
- false - Disables generation of debugging attributes

Note: Disabling debugging attributes reduces the size of temporary files and thus reduces memory consumption. However, the log messages no longer have the source information available and thus the ability to debug problems might deteriorate.

## generate.copy.outer

Adjust how output is generated for content that is located outside the directory containing the input resource (DITA map or topic). The following values are supported:

- 1 (default) - Do not generate output for content that is located outside the DITA map directory.
- 3 - Shift the output directory so that it contains all output for the publication.

See Handling content outside the map directory on page 44 for more information.

## link-crawl

Specifies whether to crawl only those topic links found in maps, or all discovered topic links. The allowed values are map and topic; the default value is topic.

## onlytopic.in.map

Specifies whether files that are linked to, or referenced with a @conref attribute, generate output. The allowed values are true and false; the default value is false.

If set to true, only files that are referenced directly from the map will generate output.

## outer.control

Specifies whether to warn or fail if content is located outside the directory containing the input resource (DITA map or topic). The following values are supported:

- fail - Fail quickly if files are going to be generated or copied outside of the directory.
- warn (default) - Complete the operation if files will be generated or copied outside of the directory, but log a warning.
- quiet - Quietly finish without generating warnings or errors.

<!-- image -->

Warning: Microsoft HTML Help Compiler cannot produce HTML Help for documentation projects that use outer content. The content files must reside in or below the directory containing the root map file, and the map file cannot specify ".." at the start of the @href attributes for &lt;topicref&gt; elements.

Specifies the name and location of the output directory.

This parameter corresponds to the command-line option --output.

By default, the output is written to the out subdirectory of the current directory.

## output.dir

## parallel

Run processes in parallel when possible. The allowed values are true and false; the default value is false.

## processing-mode

Specifies how DITA-OT handles errors and error recovery. The following values are supported:

- strict - When an error is encountered, DITA-OT stops processing
- lax (default) - When an error is encountered, DITA-OT attempts to recover from it
- skip - When an error is encountered, DITA-OT continues processing but does not attempt error recovery

## remove-broken-links

Remove broken related links. The allowed values are true and false; the default value is false.

## result.rewrite-rule.class

Specifies the name of the Java class used to rewrite filenames.

The custom class should implement the org.dita.dost.module.RewriteRule interface.

## result.rewrite-rule.xsl

Specifies the name of the XSLT file used to rewrite filenames.

See Adjusting file names in map-first pre-processing for details.

## root-chunk-override

Override for map chunk attribute value.

Acceptable values include any value normally allowed on the @chunk attribute. If the map does not have a @chunk attribute, this value will be used; if the map already has a @chunk attribute specified, this value will be used instead.

Temporary file store type. The allowed values are file and memory; the default value is file.

In-memory processing provides performance advantages in I/O bound environments such as cloud computing platforms, where processing time depends primarily on how long it takes to read and write temporary files. For more information, see Store API - Processing in memory on page 76.

Important: Custom plug-ins that expect to find certain files on disk in the temporary directory will not work with in-memory processing.

Specifies the output format (transformation type).

This parameter corresponds to the command-line argument --format.

You can create plug-ins to add new output formats; by default, the following values are available:

- dita
- eclipsehelp
- html5
- htmlhelp
- markdown, markdown\_gitbook, and markdown\_github
- pdf

## store-type

## transtype

## validate

Specifies whether DITA-OT validates the content. The allowed values are true and false; the default value is true.

## Related concepts

Eclipse help transformation HTML help transformation PDF transformation XHTML transformation HTML5 transformation

## Related tasks

Setting parameters for custom HTML on page 42

For simple branded HTML pages, you can adjust the look and feel of the default output to match your company style by setting parameters to include custom CSS, header branding, or table-of-contents navigation in topics. (These changes do not require a custom plug-in.)

## Related information

Markdown output

Normalized DITA transformations

## PDF parameters

Certain parameters are specific to the PDF transformation.

## args.artlbl

Specifies whether to generate a label for each image; the label will contain the image file name. The allowed values are yes and no; the default value is no.

## args.bookmap-order

Specifies if the frontmatter and backmatter content order is retained in bookmap. The allowed values are retain and discard; the default value is discard.

## args.bookmark.style

Specifies whether PDF bookmarks are by default expanded or collapsed. The allowed values are EXPANDED and COLLAPSE.

## args.chapter.layout

Specifies whether chapter level TOCs are generated. The allowed values are MINITOC and BASIC; the default value is MINITOC.

## args.fo.userconfig

Specifies the user configuration file for FOP.

Specifies an XSL file that is used to override the default XSL transformation.

You must specify the fully qualified file name.

Specifies the path to the Antenna House Formatter executable.

Specifies the user configuration file for Antenna House Formatter.

- xhtml

Tip: See Output formats for sample command line syntax and more information on each transformation.

## args.xsl.pdf

## axf.cmd

## axf.opt

## custom.xep.config

Specifies the user configuration file for RenderX.

## customization.dir

Specifies the customization directory.

## maxJavaMemory

Specifies the amount of memory allocated to the RenderX process.

## org.dita.index.skip

Disable index processing. The allowed values are yes and no; the default value is no.

Up until DITA-OT 3.4, indexing code was provided in the PDF plug-in and only available for PDF output. In version 3.4 and above, indexing is provided by a separate plug-in to allow other transformations to access the results.

If you have overridden PDF index processing via the transform.topic2fo target in the past, you can set the org.dita.index.skip property to yes and re-enable the transform.topic2fo.index target with &lt;feature extension="depend.org.dita.pdf2.index" value="transform.topic2fo.index"/&gt; in your plug-in configuration.

## org.dita.pdf2.chunk.enabled

Enables chunk attribute processing. The following values are supported:

- true - Enables chunk processing
- false (default) - Disables chunk processing

## org.dita.pdf2.i18n.enabled

Enables internationalization (I18N) font processing to provide per-character font selection for FO renderers that do not support the font-selectionstrategy property (such as Apache FOP prior to version 2.9).

When this feature is enabled, DITA-OT uses a font mapping process that takes the content language into consideration. The mapping process uses configuration files for each language to define characters that should be rendered with certain logical fonts, and font mappings that associate each logical font to physical font files.

The following values are allowed:

- true (default) - Enables font mapping
- false - Disables font mapping

Tip: DITA-OT 4.2 includes FOP 2.9, which supports font-selectionstrategy. As of this version (or if you don't use custom character mappings), you can turn off font mapping and specify fonts directly in the XSL attributes files of your custom PDF plug-in. For background information, see Font configuration in PDF2.

## outputFile.base

Specifies the base file name of the generated PDF file. By default, the PDF file uses the base filename of the input .ditamap file. Notice: This parameter is deprecated since DITA-OT 3.0; use

args.output.base instead.

## pdf.formatter

Specifies the XSL processor. The following values are supported:

- fop (default) - Apache FOP
- ah - Antenna House Formatter
- xep - RenderX XEP Engine

## publish.required.cleanup

Specifies whether draft-comment and required-cleanup elements are included in the output. The allowed values are yes, and no.

The default value is the value of the args.draft parameter. Corresponds to the XSLT parameter publishRequiredCleanup.

Notice: This parameter is deprecated; use args.draft instead.

Theme configuration file.

## theme

## xep.dir

RenderX installation directory.

## Related concepts

PDF transformation

## Related reference

Common parameters on page 18

Certain parameters apply to all transformations that DITA Open Toolkit supports.

## HTML-based output parameters

Certain parameters apply to all HTML-based transformation types: HTML5, XHTML, HTML Help, and Eclipse help.

## args.artlbl

Specifies whether to generate a label for each image; the label will contain the image file name. The allowed values are yes and no; the default value is no.

## args.copycss

Specifies whether to copy the custom .css file to the output directory. The allowed values are yes and no; the default value is no.

If an external process will copy your custom .css file to the output directory, leave this parameter unset (or set it to no). If DITA-OT should copy the file when generating output, set it to yes.

Specifies the name of a custom .css file.

The value of this parameter should be only the file name. The absolute path to the parent directory should be specified with args.cssroot.

## args.csspath

Specifies the destination directory to which .css files are copied (relative to the output directory).

Corresponds to the XSLT parameter CSSPATH.

DITA-OT will copy the file to this location.

Tip: If args.csspath is not set, the custom CSS file (and the default CSS files) will be copied to the root level of the output folder. To copy CSS files to an output subfolder named css, set args.csspath to css.

## args.css

## args.cssroot

Specifies the source directory that contains the custom .css file. DITA-OT will copy the file from this location. Important: Enter the absolute path to the parent directory of the custom

CSS file specified with args.css.

## args.dita.locale

Specifies the language locale file to use for sorting index entries. Note: This parameter is not available for the XHTML transformation.

## args.eclipse.provider

Specifies the name of the person or organization that provides the Eclipse help.

## args.eclipse.symbolic.name

Specifies the symbolic name (aka plugin ID) in the output for an Eclipse Help project.

## args.eclipse.version

Specifies the version number to include in the output.

## args.eclipsehelp.country

Specifies the region for the language that is specified by the args.

## args.eclipsehelp.jar.name

Specifies that the output should be zipped and returned using this name.

## args.eclipsehelp.language

Specifies the base language for translated content, such as en for English.

## args.ftr

Specifies an XML file that contains content for a running footer. Corresponds to the XSLT parameter FTR. Note: The footer file should be specified using an absolute path and must contain valid XML. A common practice is to place all content into a &lt;div&gt; element. In HTML5 output, the footer file contents will be wrapped in an

HTML5 &lt;footer&gt; element with the @role attribute set to contentinfo.

## args.gen.default.meta

Generate metadata for parental control scanners, meta elements with name="security" and name="Robots". The allowed values are yes and no; the default value is no.

Corresponds to the XSLT parameter genDefMeta.

Specifies an XML file that contains content to be placed in the document head. The contents of the header file will be inserted in the &lt;head&gt; element of the generated HTML files. Tip: The header file should be specified using an absolute path and must contain valid XML. If you need to insert more than one element into the HTML page head, wrap the content in a &lt;div&gt; element. The division wrapper in the header file will be discarded when generating HTML files, and the contents

will be inserted into each page head.

## args.hdf

## args.hdr

Specifies an XML file that contains content for a running header.

Corresponds to the XSLT parameter HDR.

Note: The header file should be specified using an absolute path and must contain valid XML. A common practice is to place all content into a &lt;div&gt; element. In HTML5 output, the contents of the header file will be wrapped in an HTML5 &lt;header&gt; element with the @role attribute set to banner.

## args.hide.parent.link

Specifies whether to hide links to parent topics in the HTML or XHTML output. The allowed values are yes and no; the default value is no.

Corresponds to the XSLT parameter NOPARENTLINK.

Notice: This parameter is deprecated; use args.rellinks instead.

## args.htmlhelp.includefile

Specifies the name of a file that you want included in the HTML Help.

## args.indexshow

Specifies whether the content of &lt;indexterm&gt; elements are rendered in the output. The allowed values are yes and no; the default value is no.

## args.outext

Specifies the file extension for HTML or XHTML output.

Corresponds to the XSLT parameter OUTEXT.

## args.xhtml.classattr

Specifies whether to include the DITA class ancestry inside the XHTML elements. The allowed values are yes and no; the default value is yes.

For example, the &lt;prereq&gt; element (which is specialized from &lt;section&gt;) would generate class="section prereq". Corresponds to the XSLT parameter PRESERVE-DITA-CLASS.

Note: Beginning with DITA-OT release 1.5.2, the default value is yes. For release 1.5 and 1.5.1, the default value was no.

## args.xhtml.contenttarget

Specifies the value of the @target attribute on the &lt;base&gt; element in the TOC file.

## args.xhtml.toc

Specifies the base name of the TOC file.

## args.xhtml.toc.class

Specifies the value of the @class attribute on the &lt;body&gt; element in the TOC file.

## args.xhtml.toc.xsl

Specifies a custom XSL file to be used for TOC generation.

## args.xsl

Specifies a custom XSL file to be used instead of the default XSL transformation.

The parameter must specify a fully qualified file name.

## Related concepts

Eclipse help transformation HTML help transformation XHTML transformation HTML5 transformation

## Related tasks

Setting parameters for custom HTML on page 42

For simple branded HTML pages, you can adjust the look and feel of the default output to match your company style by setting parameters to include custom CSS, header branding, or table-of-contents navigation in topics. (These changes do not require a custom plug-in.)

Bundling CSS in a custom HTML plug-in Embedding web fonts in HTML output Inserting JavaScript in generated HTML

## Related reference

Eclipse Help parameters on page 33

Certain parameters are specific to the Eclipse help transformation.

HTML5 parameters on page 29

The HTML5 transformation shares common parameters with other HTML-based transformations and provides additional parameters that are specific to HTML5 output.

Microsoft Compiled HTML Help parameters on page 32

Certain parameters are specific to the Microsoft Compiled HTML Help (.chm) transformation.

XHTML parameters on page 32

Certain parameters are specific to the XHTML transformation.

## HTML5 parameters

The HTML5 transformation shares common parameters with other HTML-based transformations and provides additional parameters that are specific to HTML5 output.

## args.artlbl

Specifies whether to generate a label for each image; the label will contain the image file name. The allowed values are yes and no; the default value is no.

## args.copycss

Specifies whether to copy the custom .css file to the output directory. The allowed values are yes and no; the default value is no.

If an external process will copy your custom .css file to the output directory, leave this parameter unset (or set it to no). If DITA-OT should copy the file when generating output, set it to yes.

Specifies the name of a custom .css file.

The value of this parameter should be only the file name. The absolute path to the parent directory should be specified with args.cssroot.

## args.csspath

Specifies the destination directory to which .css files are copied (relative to the output directory).

Corresponds to the XSLT parameter CSSPATH.

DITA-OT will copy the file to this location.

## args.css

## args.cssroot

Tip: If args.csspath is not set, the custom CSS file (and the default CSS files) will be copied to the root level of the output folder. To copy CSS files to an output subfolder named css, set args.csspath to css.

Specifies the source directory that contains the custom .css file.

DITA-OT will copy the file from this location.

Important: Enter the absolute path to the parent directory of the custom CSS file specified with args.css.

## args.dita.locale

Specifies the language locale file to use for sorting index entries.

## args.ftr

Specifies an XML file that contains content for a running footer.

Corresponds to the XSLT parameter FTR.

Note: The footer file should be specified using an absolute path and must contain valid XML. A common practice is to place all content into a &lt;div&gt; element. In HTML5 output, the footer file contents will be wrapped in an HTML5 &lt;footer&gt; element with the @role attribute set to contentinfo.

## args.gen.default.meta

Generate metadata for parental control scanners, meta elements with name="security" and name="Robots". The allowed values are yes and no; the default value is no.

Corresponds to the XSLT parameter genDefMeta.

Specifies an XML file that contains content to be placed in the document head.

The contents of the header file will be inserted in the &lt;head&gt; element of the generated HTML files.

Tip: The header file should be specified using an absolute path and must contain valid XML. If you need to insert more than one element into the HTML page head, wrap the content in a &lt;div&gt; element. The division wrapper in the header file will be discarded when generating HTML files, and the contents will be inserted into each page head.

Specifies an XML file that contains content for a running header.

Corresponds to the XSLT parameter HDR.

Note: The header file should be specified using an absolute path and must contain valid XML. A common practice is to place all content into a &lt;div&gt; element. In HTML5 output, the contents of the header file will be wrapped in an HTML5 &lt;header&gt; element with the @role attribute set to banner.

## args.hide.parent.link

Specifies whether to hide links to parent topics in the HTML5 output. The allowed values are yes and no; the default value is no.

Corresponds to the XSLT parameter NOPARENTLINK.

Notice: This parameter is deprecated; use args.rellinks instead.

## args.html5.classattr

## args.hdf

## args.hdr

Specifies whether to include the DITA class ancestry inside the HTML5 elements. The allowed values are yes and no; the default value is yes.

## args.html5.contenttarget

Specifies the value of the @target attribute on the &lt;base&gt; element in the TOC file.

## args.html5.toc

Specifies the base name of the TOC file.

## args.html5.toc.class

Specifies the value of the @class attribute on the &lt;body&gt; element in the TOC file.

## args.html5.toc.xsl

Specifies a custom XSL file to be used for TOC generation.

## args.indexshow

Specifies whether the content of &lt;indexterm&gt; elements are rendered in the output. The allowed values are yes and no; the default value is no.

## args.outext

## args.xsl

Specifies the file extension for HTML5 output.

Corresponds to the XSLT parameter OUTEXT.

Specifies a custom XSL file to be used instead of the default XSL transformation.

The parameter must specify a fully qualified file name.

## html5.toc.generate

Generate TOC file from the DITA map. The allowed values are yes and no; the default value is yes.

## nav-toc

Specifies whether to generate a table of contents (ToC) in the HTML5 &lt;nav&gt; element of each page. The navigation can then be rendered in a sidebar or menu via CSS.

The following values are supported:

- none (default) - No table of contents will be generated
- partial - Include the current topic in the ToC along with its parents, siblings and children
- full - Generate a complete ToC for the entire map

## Related concepts

HTML5 transformation

## Related tasks

Setting parameters for custom HTML on page 42 match your company style by setting parameters to include custom CSS, header branding,

For simple branded HTML pages, you can adjust the look and feel of the default output to or table-of-contents navigation in topics. (These changes do not require a custom plug-in.)

## Related reference

HTML-based output parameters on page 26

Certain parameters apply to all HTML-based transformation types: HTML5, XHTML, HTML Help, and Eclipse help.

## XHTML parameters

Certain parameters are specific to the XHTML transformation.

## args.xhtml.contenttarget

Specifies the value of the @target attribute on the &lt;base&gt; element in the TOC file.

The default value is contentwin. Change this value to use a different target name for the table of contents.

## args.xhtml.toc

Specifies the base name of the TOC file.

## args.xhtml.toc.class

Specifies the value of the @class attribute on the &lt;body&gt; element in the TOC file.

## args.xhtml.toc.xsl

Specifies a custom XSL file to be used for TOC generation.

## Related concepts

XHTML transformation

## Related tasks

Setting parameters for custom HTML on page 42

For simple branded HTML pages, you can adjust the look and feel of the default output to match your company style by setting parameters to include custom CSS, header branding, or table-of-contents navigation in topics. (These changes do not require a custom plug-in.)

## Related reference

Common parameters on page 18

Certain parameters apply to all transformations that DITA Open Toolkit supports. HTML-based output parameters on page 26 Certain parameters apply to all HTML-based transformation types: HTML5, XHTML,

HTML Help, and Eclipse help.

## Microsoft Compiled HTML Help parameters

Certain parameters are specific to the Microsoft Compiled HTML Help (.chm) transformation.

## args.htmlhelp.includefile

Specifies the name of a file that you want included in the HTML Help.

## Related concepts

HTML help transformation

## Related reference

Common parameters on page 18

Certain parameters apply to all transformations that DITA Open Toolkit supports.

HTML-based output parameters on page 26

Certain parameters apply to all HTML-based transformation types: HTML5, XHTML, HTML Help, and Eclipse help.

## Eclipse Help parameters

Certain parameters are specific to the Eclipse help transformation.

## args.eclipse.provider

Specifies the name of the person or organization that provides the Eclipse help.

The default value is DITA.

Tip: The toolkit ignores the value of this parameter when it processes an Eclipse map.

## args.eclipse.symbolic.name

Specifies the symbolic name (aka plugin ID) in the output for an Eclipse Help project.

The @id value from the DITA map or the Eclipse map collection (Eclipse help specialization) is the symbolic name for the plugin in Eclipse. The default value is org.sample.help.doc. Tip: The toolkit ignores the value of this parameter when it processes an

Eclipse map.

## args.eclipse.version

Specifies the version number to include in the output. The default value is 0.0.0. Tip: The toolkit ignores the value of this parameter when it processes an

Eclipse map.

## args.eclipsehelp.country

Specifies the region for the language that is specified by the args.

For example, us, ca, and gb would clarify a value of en set for the args.eclipsehelp.language parameter. The content will be moved into the appropriate directory structure for an Eclipse fragment.

## args.eclipsehelp.jar.name

Specifies that the output should be zipped and returned using this name.

## args.eclipsehelp.language

Specifies the base language for translated content, such as en for English. This parameter is a prerequisite for the args.eclipsehelp.country parameter.

The content will be moved into the appropriate directory structure for an Eclipse fragment.

## Related concepts

Eclipse help transformation

## Related reference

Common parameters on page 18

Certain parameters apply to all transformations that DITA Open Toolkit supports.

HTML-based output parameters on page 26

Certain parameters apply to all HTML-based transformation types: HTML5, XHTML, HTML Help, and Eclipse help.

## Other parameters

These parameters enable you to reload style sheets that DITA-OT uses for specific preprocessing stages.

## dita.html5.reloadstylesheet dita.preprocess.reloadstylesheet dita.preprocess.reloadstylesheet.clean-map dita.preprocess.reloadstylesheet.conref dita.preprocess.reloadstylesheet.lag-module dita.preprocess.reloadstylesheet.mapref dita.preprocess.reloadstylesheet.mappull dita.preprocess.reloadstylesheet.maplink dita.preprocess.reloadstylesheet.topicpull dita.xhtml.reloadstylesheet

Specifies whether DITA-OT reloads the XSL style sheets that are used for the transformation. The allowed values are true and false; the default value is false. During the pre-processing stage, DITA-OT processes one DITA topic at a time, using the same XSLT stylesheet for the entire process. These parameters control whether Ant will use the same Transformer object in Java, the object that handles the XSLT processing, for all topics, or create a separate Transformer for each topic. The default (false) option uses the same Transformer, which is a little faster, because it will not need to parse/compile the XSLT stylesheets and only needs to read the source trees with document() once. The downside is that it will not release the source trees from memory, so you can run out of memory. Tip: For large projects that generate Java out-of-memory errors during transformation, set the parameter to true to allow the XSLT processor to release memory. You may also need to increase the memory available to Java.

## Related tasks

Increasing Java memory allocation

## Related reference

Other error messages

## Chapter 3

## Configuration properties

## Topics:

- The .ditaotrc configuration file
- The local.properties file
- The plugin.properties file
- The configuration.properties file
- Internal Ant properties

DITA-OT uses .properties files and internal properties that store configuration settings for the toolkit and its plug-ins. Configuration properties are available to both Ant and Java processes, but unlike argument properties, they cannot be set at run time.

When DITA-OT starts the Ant process, it looks for property values in the following order and locations:

1. Any property passed to Ant from the command line with - Dproperty or --property=value
2. A custom property file passed with --propertyfile
3. A .ditaotrc configuration file in the current directory or any ancestor directory, in the user's home directory, or in the root directory of the DITA-OT installation
4. A local.properties file in the root directory of the DITAOT installation
5. The lib/org.dita.dost.platform/plugin.properties file
6. The configuration.properties file

If a given property is set in multiple places, the first value "wins" and subsequent entries for the same property are ignored.

You can use this mechanism to override DITA-OT default settings for your environment by passing parameters to the dita command with --property=value, or using entries in runtime configurations or .properties files.

## The .ditaotrc configuration file

As of DITA-OT 4.2, new files can be used to store DITA-OT runtime configurations in multiple places to support fine-grained configuration layers.

DITA-OT looks for .ditaotrc configuration files in the current directory or any ancestor directory first, then in the user's home directory, and finally in the root directory of the DITA-OT installation. These files are read in order and combined with the contents of the local.properties file in the toolkit directory.

The first occurrence of a property takes precedence. This approach can be used to define multiple layers of configuration, so personal defaults that apply to multiple projects can be stored in the home folder, with local overrides in project folders.

For example, if the current directory includes a .ditaotrc file that sets

```
pdf.formatter=fop
```

and the user's home directory has a .ditaotrc file with the following content,

```
pdf.formatter=xep
```

```
args.grammar.cache=no
```

DITA-OT will be run as if the following options were set on the command line:

```
--pdf.formatter=fop --args.grammar.cache=no
```

Tip: As of DITA-OT 4.2, any configurations in local.properties files should be migrated to .ditaotrc files.

## The local.properties file

A local.properties file in the root directory of the DITA-OT installation can be used to override the default values of various DITA-OT parameters.

<!-- image -->

Attention: The local.properties file is still supported for backwards compatibility, but as of DITA-OT 4.2, any local configurations should be migrated to .ditaotrc configuration files.

If you always use the same rendering engine to produce PDF output for all of your projects, you could create a local.properties file in the root directory of your DITA-OT installation to set the pdf.formatter parameter and additional options for the XSL processor:

```
1 #·Use·RenderX·XEP·Engine·for·PDF·output 2 pdf.formatter·=·xep 3 4 #·Specify·the·user·configuration·file·for·RenderX
```

```
5 custom.xep.config·=·/path/to/custom.config
```

Backslash "\" characters in .properties files must be escaped with a second backslash as "\\". If you use Antenna House Formatter on a Windows system, for example, you would set the path to the command using a properties file entry like this:

```
1 #·Use·Antenna·House·Formatter·for·PDF·output 2 pdf.formatter·=·ah 3 4 #·Specify·the·path·to·the·Antenna·House·Formatter·command 5 axf.cmd=C:\\Program·Files\\Antenna·House\\AHFormatterV62
```

Note: This file can only be used to set Ant property values that can be passed as argument parameters to the command line. The DITA-OT Java code does not read this file.

## The plugin.properties file

The plugin.properties file is used to store configuration properties that are set by the plug-in installation process.

The file is located in the config/org.dita.dost.platform directory of the DITA-OT installation and stores a cached version of the plug-in configuration used by the Java code.

The contents of this file depend on the installed plug-ins. Each plug-in may contribute properties such as the path to the plug-in folder, supported extensions and print transformation types.

<!-- image -->

Warning: The plugin.properties file is regenerated each time the plug-in integration process is run, so it should not be edited manually as these changes would be lost the next time a plug-in is installed or removed.

## The configuration.properties file

The configuration.properties file controls certain common properties, as well as some properties that control PDF processing.

The contents of the config/configuration.properties file are added to the DITA-OT configuration in the dost-configuration.jar file when the plug-in integration process runs. The following properties are typically set in this file:

## compatibility.keyref.treat-blank-as-empty

When set to true, this property enables a compatibility mode that processes key references that contain only whitespace characters like earlier versions of DITA-OT (prior to version 4.2.4). This behavior is not correct according to the DITA specification, but this setting ensures that existing content that relies on this behavior will be processed in the same way as in earlier versions. Set this property to false to skip these references as intended in the DITA specification.

<!-- image -->

## default.cascade

Specifies the processing default value for the DITA 1.3 @cascade attribute, which determines how map-level metadata attributes are applied to the children of elements where the attributes are specified. DITA-OT uses the merge value by default for backwards compatibility with DITA 1.2 and earlier.

<!-- image -->

Warning: This property can only be set in configuration.properties and should not be modified.

## temp-file-name-scheme

This setting specifies the name of the Java class that defines how the source URL of a topic is mapped to the URL of the temporary file name. The current default method uses a 1:1 mapping, though future implementations may use alternative approaches such as hashes or full absolute paths as file names.

<!-- image -->

Warning: This property can only be set in configuration.properties and should not be modified.

Warning: This property can only be set in configuration.properties.

## filter-attributes

Specifies additional attributes to be used for filtering, in addition to those defined in the DITA specification. The value is a comma-separated list of attribute QNames in Clark notation.

For example, to permit filtering by @importance and @status attributes, set:

```
filter-attributes = importance, status
```

## flag-attributes

Specifies additional attributes to be used for flagging, in addition to those defined in the DITA specification. The value is a comma-separated list of attribute QNames in Clark notation.

For example, to enable flagging based on a custom @cms:review attribute, set:

```
flag-attributes = {http://www.cms.com/}review
```

With this setting, a DITAVAL file could be used to flag content marked as new with a purple background:

```
<val xmlns:cms="http://www.cms.com/"> backcolor="purple"/>
```

```
<prop action="flag" att="cms:review" val="new" </val>
```

## cli.color

Specifies whether the dita command prints colored output on the command line console. When set to true, error messages in dita command output will appear in red on terminals that support ANSI escape codes, such as on Linux or macOS. Set to false to disable the color. (Colored output is not supported on Windows consoles such as cmd.exe or PowerShell).

## default.coderef-charset

Specifies the default character set for code references.

A semicolon-separated list of directory paths that DITA-OT searches for plug-ins to install; any relative paths are resolved against the DITA-OT base directory. Any immediate subdirectory that contains a plugin.xml file is installed.

Tip: You can use this property to test custom plug-ins that are stored in other locations. For example, to install all of the sample plug-ins that are included in the DITA-OT documentation, append ;docsrc/samples/plugins to the property value and run dita --install. You can maintain custom plug-ins in version-controlled repositories outside of the DITA-OT installation directory, and add the repository locations to the list of plug-in directories here to test your code.

## plugin.ignores

A semicolon-separated list of directory names to be ignored during plugin installation; any relative paths are resolved against the DITA-OT base directory.

## plugin.order

## plugindirs

## registry

Defines the list (and order) of plug-in repositories that are searched for available plug-ins during the installation process. In addition to the main plugin registry at dita-ot.org/plugins, you can create a registry of your own to store the custom plug-ins for your company or organization. To add a new entry, append the URL for your custom registry directory to the registry key value, separating each entry with a space. For more information, see Adding plug-ins via the registry.

## org.dita.pdf2.i18n.enabled

Enables internationalization (I18N) font processing to provide per-character font selection for FO renderers that do not support the font-selectionstrategy property (such as Apache FOP prior to version 2.9).

When this feature is enabled, DITA-OT uses a font mapping process that takes the content language into consideration. The mapping process uses configuration files for each language to define characters that should be rendered with certain logical fonts, and font mappings that associate each logical font to physical font files.

The following values are allowed:

- true (default) - Enables font mapping
- false - Disables font mapping

Tip: DITA-OT 4.2 includes FOP 2.9, which supports font-selectionstrategy. As of this version (or if you don't use custom character mappings), you can turn off font mapping and specify fonts directly in the XSL attributes files of your custom PDF plug-in. For background information, see Font configuration in PDF2.

## default.coderef-charset

As of DITA-OT 3.3, the default character set for code references can be changed by specifying one of the character set values supported by the Java Charset class.

## Related information

DITA 1.3 specification: Cascading of metadata attributes in a DITA map Example: How the @cascade attribute functions Font configuration in PDF2

## Internal Ant properties

DITA-OT uses these Ant properties in certain internal operations. They are not intended for general use, but may be adjusted by plug-in developers to configure custom transform types.

<!-- image -->

Attention: Internal properties are subject to change from one version of DITA-OT to another.

## include.rellinks

Defines the order in which plug-ins are processed. In XML catalog files, the order of imports is significant. If multiple plug-ins define the same thing (differently), the first catalog entry "wins". DITA-OT uses this property to define the order in which catalog entries are written. This mechanism is currently used to ensure that DITA 1.3 grammar files take precedence over their DITA 1.2 equivalents.

A space-separated list of link roles to be output; the #default value token represents links without an explicit role (those for which no @role attribute is defined). Defined by args.rellinks, but may be overridden directly. Valid roles include:

- parent
- child
- sibling
- friend
- next
- previous
- cousin
- ancestor
- descendant
- sample
- external
- other

## temp.output.dir.name

This property can be used to place all output in an internal directory, so that a final step in the transform type can do some form of post-processing before the files are placed in the specified output directory. For example, if a custom HTML5 transform sets the property to zip\_dir, all output files (including HTML, images, and CSS) will be placed within the directory zip\_dir in the temporary processing directory. A final step can then be used to add more files, zip the directory, and return that zip to the designated output directory.

## Chapter 4

## Customizing HTML output

## Topics:

- Setting parameters for custom HTML
- Customizing HTML with a .properties file

You can modify the look and feel of your HTML output by changing parameter settings to include custom CSS, headers and footers, or table-of-contents navigation in topics.

## Related concepts

Custom HTML plug-ins

## Related information

## [Bootstrapping DITA - Customizing HTML output for modern web frameworks](https://www.oxygenxml.com/events/2017/dita-ot_day.html#Bootstrapping_DITA)

Web developers often use CSS frameworks, HTML5 boilerplate or component libraries like Bootstrap or Foundation to quickly build robust, responsive sites. With custom HTML plug-ins, DITA-OT can be extended to produce HTML5 output that makes use of these common templates so that generated documents can build on existing front-end solutions. This talk will outline the process, using the DITA-OT project website at dita-ot.org as an example.

## Setting parameters for custom HTML

For simple branded HTML pages, you can adjust the look and feel of the default output to match your company style by setting parameters to include custom CSS, header branding, or table-of-contents navigation in topics. (These changes do not require a custom plug-in.)

## Related concepts

XHTML transformation HTML5 transformation

## Related reference

Common parameters on page 18

Certain parameters apply to all transformations that DITA Open Toolkit supports.

HTML-based output parameters on page 26

Certain parameters apply to all HTML-based transformation types: HTML5, XHTML, HTML Help, and Eclipse help.

XHTML parameters on page 32

Certain parameters are specific to the XHTML transformation.

HTML5 parameters on page 29

The HTML5 transformation shares common parameters with other HTML-based transformations and provides additional parameters that are specific to HTML5 output.

## Adding navigation to topics

In HTML5 output, you can set a parameter to include table-of-contents navigation in the &lt;nav&gt; element of each page. The navigation can be rendered in a sidebar or menu via CSS.

Earlier versions of DITA-OT used the TocJS transformation to render a JavaScript-based table of contents in an XHTML frameset for topic navigation. Recent toolkit versions provide a modern HTML5 navigation alternative.

As of DITA-OT 2.2, the nav-toc parameter can be used in HTML5 transformations to embed navigation directly in topics using native HTML5 elements without JavaScript or framesets.

1. Set the nav-toc parameter to one of the following options:
- The partial option creates a table of contents with the portion of the navigation hierarchy that contains the current topic (along with its parents, siblings and children).
- The full option embeds the complete navigation for the entire map in each topic.
2. Optional: Add custom CSS rules to style the navigation.

For example, the DITA-OT documentation stylesheet includes the following rules to place the table of contents on the left side of the browser viewport and highlight the current topic in bold:

```
1 /*·Style·ToC·nav·as·sidebar·on·desktop·*/ 2 @media·screen·and·(min-width:·992px)·{ 3 ··nav.toc·{ 4 ····float:·left; 5 ····width:·300px; 6 ··} 7 } 8 9 nav.toc·li.active·>·a·{ 10 ··font-weight:·var(--font-weight-bold); 11 }
```

Tip: For an example of HTML output generated using this method, see the HTML5 version of the DITA-OT documentation included in the installation folder under doc/index.html.

## Adding custom CSS

To modify the appearance of the default HTML output that DITA Open Toolkit generates, you can reference a custom Cascading Style Sheet (CSS) file with the typography, colors, and other presentation aspects that define your corporate identity.

You can use this approach when you need to adjust the look and feel of the default output for a single project, but don't want to create a custom DITA-OT plug-in.

You can version the CSS file along with the DITA source files in your project, so stylesheet changes can be tracked along with modifications to topic content.

You may also find this approach useful as you develop a custom stylesheet. Once the CSS rules stabilize, you can bundle the CSS file in a custom DITA-OT plug-in to ensure consistent HTML output across projects.

1. Create a custom CSS file and store it in your project along with your DITA source files.

Note: As a starting point, you can use the CSS file that is used for the DITA-OT documentation. This file is available in the installation folder under docsrc/resources/ dita-ot-doc.css.

2. Set the args.css parameter to the name of your custom CSS file.

The value of this parameter should be only the file name. You can specify the absolute path to the file with args.cssroot.

3. Set the args.copycss parameter to yes.

This setting ensures that your custom CSS file will be copied to the output directory.

4. Set args.cssroot to the absolute path of the folder that contains your custom CSS file.
5. Optional: Set args.csspath to specify the location of the CSS file in the output folder.

If args.csspath is not set, the custom CSS file will be copied to the root level of the output folder. To copy the CSS file to a subfolder named css, set args.csspath to css.

Tip: For an example of HTML output generated using this method, see the HTML5 version of the DITA-OT documentation included in the installation folder under doc/index.html.

## Related tasks

Bundling CSS in a custom HTML plug-in

## Adding custom headers and footers

You add a custom header to include a publication title, company logo, or other common branding elements in HTML output. A custom footer can also be added with copyright information, legal boilerplate, or other fine print.

In HTML5 output, the contents of the header file will be wrapped in an HTML5 &lt;header&gt; element with the @role attribute set to banner. The footer file contents are wrapped in an HTML5 &lt;footer&gt; element with the @role attribute set to contentinfo.

For example, the DITA-OT documentation includes a simple header banner with the publication title and a horizontal rule to separate the header from the generated topic content:

```
1 <div·class="header"> 3 ··<hr/>
```

```
2 ··<p>DITA·Open·Toolkit</p> 4 </div>
```

Note: Header and footer files should be specified using absolute paths and must contain valid XML. A common practice is to place all content into a &lt;div&gt; element.

1. Set args.hdr to include an XML file as a running header that appears above the page content.
2. Set args.ftr to include an XML file as a running footer that appears below the page content.
3. Optional: Add custom CSS rules to style headers and/or footers.

For example, the DITA-OT documentation stylesheet includes the following header rules:

```
1 .header·{ 2 ··margin-bottom:·1rem; 3 ··padding:·0·12px; 4 } 5 6 .header·p·{ 7 ··color:·var(--headings-color); 8 ··font-size:·1.5rem; 9 ··margin:·0·0·16px; 10 } 11 12 .header·hr·{ 13 ··border:·0; 14 ··border-bottom:·1px·solid·var(--secondary-light); 15 ··height:·0; 16 }
```

Tip: For an example of HTML output generated using this method, see the HTML5 version of the DITA-OT documentation included in the installation folder under doc/index.html.

## Handling content outside the map directory

By default, DITA-OT assumes content is located in or beneath the directory containing the DITA map file. The generate.copy.outer parameter can be used to adjust how output is generated for content that is located outside the map directory.

## Background

This is an issue in the following situations:

- The DITA map is in a directory that is a peer to directories that contain referenced objects.
- The DITA map is in a directory that is below the directories that contain the referenced objects.

Let's assume that the directory structure for the DITA content looks like the following:

```
images/ fig.png maps/ start.ditamap topics/ topic.dita
```

The DITA map is in the maps directory, the topics are in the topics directory, and the images are in the images directory.

## Exclude content outside the map directory

Let's assume that you run the HTML5 transformation. By default, DITA-OT uses the generate.copy.outer parameter with a value of 1, which means that no output is generated for content that is located outside the DITA map directory.

You receive only the following output:

```
index.html commonltr.css commonrtl.css
```

The index.html file contains the navigation structure, but all the links are broken, since no HTML files were built for the topics.

How do you fix this? By adjusting the parameter setting to shift the output directory.

## Shift the output directory to include all content

To preserve the links to referenced topics and images and make it easier to copy the output directory, set the generate.copy.outer parameter to 3.

Now your output directory structure resembles the structure of the source directory:

```
images/ fig.png maps/ index.html topics/ topic.html commonltr.css commonrtl.css
```

The index.html file is in the maps directory, the HTML files for the topics are in the topics directory, and the referenced images are in the images directory.

Tip: If args.csspath is not set, the default CSS files (and any custom CSS files specified via args.css) will be copied to the root level of the output folder. To copy CSS files to an output subfolder named css, set args.csspath to css.

## Customizing HTML with a .properties file

You can also use a .properties file to reference a set of build parameters when building output with the dita command. The DITA-OT documentation uses a .properties file to include custom CSS, header branding, and table-of-contents navigation in the HTML5 output.

1. Create a .properties file to store the parameter settings for your customization.

Tip: You can use one of the sample .properties files from the DITA-OT documentation as a starting point for your own customizations. These files are available in the installation folder under docsrc/samples/properties/.

For example:

```
1 #·Directory·that·contains·the·custom·.css·file: 2 args.cssroot·=·${args.input.dir}/css/ 3 4 #·Custom·.css·file·used·to·style·output: 5 args.css·=·style.css 6 7 #·Copy·the·custom·.css·file·to·the·output·directory: 8 args.copycss·=·yes 9 10 #·Location·of·the·copied·.css·file·relative·to·the·output: 11 args.csspath·=·branding 12 13 #·Generate·a·full·navigation·TOC·in·topic·pages: 14 nav-toc·=·full
```

Figure 1: The docsrc/samples/properties/sequence-html5.properties file

2. Reference your .properties file with the dita command when building your output.

dita --input=my.ditamap --format=html5 --propertyfile=my.properties

Note: For an example of HTML output generated using this method, see the HTML5 version of the DITA-OT documentation included in the installation folder under doc/ index.html.

## Chapter 5

## Customizing PDF output

## Topics:

- PDF customization approaches
- Generating revision bars
- PDF themes

You can adjust various aspects of PDF output by changing parameter settings or using a theme file. For more complex customizations, you can create or install custom plug-ins.

For example:

- To print the file names of the graphics underneath figures, set args.artlbl to yes.
- To disable the subsection links on the first page of each chapter, set args.chapter.layout to BASIC.
- To change the name of the PDF file to something other than the input map name, set outputFile.base to the desired file name (without the .pdf extension).

Note: For the full list of settings for PDF output, see PDF parameters on page 24.

## Related concepts

Custom PDF plug-ins

## Related information

Books on page 150 Several DITA-related publications include information on configuring and customizing DITA Open Toolkit with detailed examples on creating custom plug-ins for PDF output.

## PDF customization approaches

Various methods may be used to customize the PDF output that DITA Open Toolkit produces. Each of these approaches have advantages and shortcomings that should be considered when preparing a customization project.

Note: Some of these methods are considered "anti-patterns" with disadvantages that outweigh their apparent appeal. In most cases, you should create a custom PDF plug-in.

## Why not edit default files?

When first experimenting with PDF customization, novice users are often tempted to simply edit the default org.dita.pdf2 files in place to see what happens.

As practical as this approach may seem, the DITA-OT project does not recommend changing any of the files in the default plug-ins.

While this method yields quick results and can help users to determine which files and templates control various aspects of PDF output, it quickly leads to problems, as any errors may prevent the toolkit from generating PDF output.

<!-- image -->

Warning: Any changes made in this fashion would be overwritten when upgrading to newer versions of DITA-OT, so users that have customized their toolkit installation in this way are often "stuck" on older versions of the toolkit and unable to take advantage of improvements in recent versions of DITA-OT.

## Using the Customization folder

The original Idiom plug-in used its own extension mechanism to provide overrides to the PDF transformation. With this approach, a dedicated folder within the plug-in is used to store customized files.

Files in the org.dita.pdf2/Customization folder can override their default counterparts, allowing users to adjust certain aspects of PDF output without changing any of the plug-in's default files, or specifying additional parameters when generating output.

Important: While this approach is slightly better than editing default files in place, it can still cause problems when upgrading the toolkit to a new version. Since the Customization folder is located within the org.dita.pdf2 plug-in's parent directory, users must take care to preserve the contents of this folder when upgrading to new toolkit versions.

Although recent versions of DITA-OT still support this mechanism to ensure backwards compatibility, this practice is deprecated in favor of custom PDF plug-ins.

Tip: Users who have used the Customization folder to modify the default PDF output are encouraged to create a custom PDF plug-in instead. In many cases, this may be as simple as copying the contents of the Customization folder to a new subfolder in the plugins folder and creating the necessary plugin.xml file and an Ant script to define the transformation type.

## Specifying an external customization directory

To ensure that overrides in customization folders are not overwritten when upgrading DITAOT to a new release, an external customization directory can be specified at build time or in build scripts via the customization.dir parameter.

This method is preferable to the use of the org.dita.pdf2/Customization folder, as the contents of external folders are unaffected when upgrading DITA-OT. In distributed environments, users can use local installations of DITA-OT, yet still take advantage of common customizations stored in a network location available to the entire team, such as a

shared drive.

It can also be useful in environments where corporate policy, CMS permissions, or network access rights prevent changes to the toolkit installation, which may prohibit the installation of custom plug-ins.

Tip: Users who specify external customization directories via customization.dir are encouraged to create a custom PDF plug-in if possible.

## Combining custom plug-ins &amp; customization directories

A common custom plug-in may be used to store base overrides that are applicable to all

company publications, and the customization.dir parameter can be passed at build time to override individual settings as necessary for a given project or publication. In this case, any settings in the customization directory will take precedence over their counterparts in the custom plug-in or default org.dita.pdf2 plug-in.

This approach allows a single custom plug-in to be shared between multiple publications or the entire company, without the need to create additional plug-in dependencies per project.

However, the use of multiple customization mechanisms can make it difficult to debug the precedence cascade and determine the origin of local formatting or processing overrides.

Tip: In most scenarios, the use of dedicated PDF customization plug-ins is preferable. Common customizations can be bundled in one plug-in, and any project-specific overrides can be maintained in separate plug-ins that build on the base branding or other settings in the common custom plug-in.

## Related concepts

Custom PDF plug-ins

PDF themes on page 50

DITA-OT 4.0 includes the com.elovirta.pdf plug-in, which extends the default PDF2 plugin with a new theme parameter. The --theme option takes a path to a theme file and changes the styling of the PDF output without requiring changes to XSLT stylesheets.

## Generating revision bars

You can generate revision bars in your PDF output by using the @changebar and @color attributes of the DITAVAL &lt;revprop&gt; element.

The DITA specification for the @changebar attribute of the &lt;revprop&gt; element simply says:

@changebar When flag has been set, specify a changebar color, style, or character, according to the changebar support of the target output format. If flag has not been set, this attribute is ignored.

The current version of DITA Open Toolkit uses two &lt;revprop&gt; attribute values to define revision bars:

- The @changebar attribute value defines the style to use for the line. The list of possible values is the same as for other XSL-FO rules (see @change-bar-style). The default value is groove.

- The @color attribute value specifies the change bar color using any color value recognized by XSL-FO, including the usual color names or a hex color value. The default value is black.

```
<revprop action="flag" changebar="solid" color="green"/>
```

## Figure 2: Sample revision bar configuration

DITA-OT uses a default offset of 2 mm to place the revision bar near the edge of the text column. The offset, placement and width are not currently configurable via attribute values.

XSL-FO 1.1 does not provide for revision bars that are not rules, so there is no way to get text revision indicators instead of rules, for example, using a number in place of a rule. Antenna House Formatter provides a proprietary extension to enable this, but the DITA-OT PDF transformation does not take advantage of it.

## PDF themes

DITA-OT 4.0 includes the com.elovirta.pdf plug-in, which extends the default PDF2 plugin with a new theme parameter. The --theme option takes a path to a theme file and changes the styling of the PDF output without requiring changes to XSLT stylesheets.

Themes can be used to adjust basic settings like cover page images, page sizes, numbering, font properties, background colors and borders, spacing, and running content like page headers and footers.

To generate PDF output with a custom theme, pass the theme file to the dita command with the --theme option:

```
dita --project=samples/project-files/pdf.xml \ --theme=path/to/custom-theme-file.yaml
```

The following topics provide details on the theme file formats and supported configuration options.

## Related concepts

PDF customization approaches on page 48

Various methods may be used to customize the PDF output that DITA Open Toolkit produces. Each of these approaches have advantages and shortcomings that should be considered when preparing a customization project.

## Custom PDF plug-ins

## Related information

```
Simpler custom PDFs - The technical details
```

Technical description of how the new theme plug-in processes theme files to produce PDF output. We go through how code generation is used to produce XSLT templates that build on PDF2 processing and how that allows us to produce PDFs without coding XSLT. No prior experience with PDF2 customization is required.

```
Simpler custom PDFs - The user perspective
```

Many tech writers find it hard to customize the DITA Open Toolkit's default PDF output. Even relatively minor adjustments require knowledge of XSLT, attribute sets, DITA-OT plug-ins, and a bit of research to figure out what you need to change. What if there were an easier way? The DITA-OT project team has been working on an alternative mechanism that can be used to configure basic formatting in a simple plain-text theme file. This approach makes it easier to adjust page sizes, headers and footers, and various attributes for common elements. While complex customizations would still require a custom plug-in, if you just need to tweak a few font families and colors to approximate your company branding, this new alternative might be all you need.

## Page settings

Page size and orientation can be set with the size and orientation keys. Page margins are set with the top, outside, bottom, and inside keys.

```
page: size: A4 orientation: portrait top: 20mm outside: 20mm bottom: 20mm inside: 30mm mirror-margins: true
```

The size key supports the following values:

- A3
- A4
- A5
- Executive
- JIS B5
- Tabloid
- Legal
- Letter
- PA4

If a required page size is not supported, height and width keys can be used to define the page size.

Use the mirror-margins key to set up facing pages for double-sided documents.

When this key is set to true, the margins of the left page are a mirror image of those on the right page. The inside margins of left and right pages are the same, and the outside margins of left and right pages are identical.

The mirror margins setting defaults to false.

## Header and footer

The content key in header or footer can be used to add text to running header or footer content. Content can include static text, or reference variables using curly braces.

The following variable fields are currently supported:

- {title}: Map title
- {chapter-or-part-or-appendix}: Map chapter, part, or appendix number and title
- {chapter}: Map chapter number and title
- {chapter-title}: Map chapter title
- {chapter-number}: Map chapter number
- {part}: Map part number and title
- {part-title}: Map part title
- {part-number}: Map part number
- {appendix}: Map appendix number and title
- {appendix-title}: Map appendix title
- {appendix-number}: Map appendix number
- {folio}: Current page number

- {folio-with-total}: Current page number with total number of pages
- {page-number}: Current page number
- {page-count}: Total number of pages
- {year}: Current year

```
header:
```

```
content: '{title} - {chapter}' border-bottom: solid 1pt black
```

## Header and footer size and alignment

To adjust the placement of page headers and footers, define the Page settings and use the extent and display-align keys.

```
page: size: A4 # The body content starts 30 mm from top of page edge. top: 30mm outside: 20mm # The body content ends 30 mm from bottom of page edge. bottom: 30mm inside: 20mm header: content: '{title}' # The header starts directly from top of page edge and is 20 mm high. extent: 20mm # The header starts 20 mm from start/left of page edge start-indent: 20mm # The header content is vertically aligned to bottom of header. display-align: after footer: content: '{folio-with-total}' # The footer starts directly from bottom of page edge and is 20 mm high. extent: 20mm # The footer starts 20 mm from start/left of page edge start-indent: 20mm # The footer content is vertically aligned to top of footer. display-align: before
```

If extent is not set, the value defaults to page top for header and page bottom for footer.

## Simple header and footer

The same headers and footers can be used on all pages.

```
header: content: '{title}' start-indent: 10mm end-indent: 10mm border-bottom: solid 1pt black text-align: center footer: content: '{folio-with-total}' start-indent: 10mm end-indent: 10mm border-top: solid 1pt black text-align: center
```

<!-- image -->

## Duplex header and footer

To define separate headers or footers for recto (right) and verso (left) pages, use the odd and even keys.

```
# Generate duplex header and footer mirror-page-margins: true header: start-indent: 10mm end-indent: 10mm padding-after: 6pt border-bottom: solid 1pt black odd: content: '{title}' # On odd/right/recto pages, horizontally align content to end/right side. text-align: end even: content: '{chapter}' # On even/left/verso pages, horizontally align content to start/left side. text-align: start footer: start-indent: 10mm end-indent: 10mm padding-after: 6pt border-bottom: solid 1pt black odd: content: '{folio-with-total}' text-align: end even: content: '{folio-with-total}' text-align: start
```

## Header image

To add an image to page headers, use the background-image key and adjust the placement via padding, space-before, start-indent, etc.

```
header: content: 'DITA-OT' # Text starts 25 mm from left page edge. start-indent: 25mm # Header starts 10 mm from top page edge. space-before: 10mm # Header height is 10 mm line-height: 10mm # Image left edge is 15 mm from left text edge (10 mm from left page edge) padding-left: 15mm text-align: start font-family: Helvetica dominant-baseline: middle # 10 mm x 10 mm image background-image: dita-ot-logo.svg background-repeat: no-repeat
```

## Styles

The presentation of various block and inline elements can be adjusted by setting style keys. Each category takes XSL-FO key definitions and keys specific to that style.

While the style keys may look like CSS, the keys are XSL-FO properties and the underlying PDF2 plug-in does not use CSS compatibility properties.

- Instead of padding-top, use padding-before.
- Instead of margin-left, use start-indent. Note that these two keys do not have matching semantics, see XSL 1.1.

The built-in default theme defines base key values that extend the PDF2 default styling. To define common settings of your own, create a theme file for shared settings, and use the extends key in other themes to build on the common foundation.

```
style: body: font-family: serif font-size: 12pt space-after: 6pt space-before: 6pt start-indent: 25pt topic: font-size: 26pt
```

```
font-family: sans-serif link:
```

```
color: blue text-decoration: underline
```

## XSL-FO extension properties

In addition to the block and inline styles, themes support XSL-FO extension properties implemented by XSL formatters:

- background-size: [ &lt;length&gt; | &lt;percentage&gt; | auto ]{1,2} - Size of background image.

## Block styles

The presentation of block elements can be adjusted by setting style keys. Block keys support styling properties from XSL fo:block and XSL extensions.

Block keys

## appendix

Appendix title.

## appendix-toc

Appendix table of contents.

- maximum-level: &lt;n&gt; - Number of TOC levels to show

## appendix-toc-&lt;n&gt;

TOC entry in appendix TOC. &lt;n&gt; is a number ranging from 1 to 6, representing each of the six TOC entry levels.

## body

Default body text, for example &lt;p&gt; elements.

## chapter

Chapter title.

- title-numbering: 'true' | 'false'

## chapter-toc

Chapter table of contents.

- maximum-level: &lt;n&gt; - Number of TOC levels to show

## chapter-toc-&lt;n&gt;

TOC entry in chapter TOC. &lt;n&gt; is a number ranging from 1 to 6, representing each of the six TOC entry levels.

## codeblock

Code block element.

- line-numbering: 'true' | 'false' - Line numbering.
- show-whitespace: 'true' | 'false' - Show whitespace characters.

## cover

```
Cover page. cover-title Cover page title.
```

- content: content-template

## cover-titlealt

Cover page subtitle or alternative title.

dl Definition list element.

- dl-type: 'table' | 'list' | 'html' - Style definition list as bulleted list or indented list.

```
example Example element. example-title
```

fig Example element title.

Figure element.

- caption-number: 'chapter' | 'document' - Number figures with chapter prefix or use whole document numbering.
- caption-position: 'before' | 'after' - Place figure caption before or after figure.

## fig-caption

Figure caption.

- content: Contents of figure caption. Supported fields are:
- number: caption number
- title: caption contents

## glossary

Glossary title.

Topic titles. &lt;n&gt; is a number ranging from 1 to 6, representing each of the six heading levels.

- title-numbering: 'true' | 'false'
- content - Content template.

```
hazardstatement Hazard statement element. hazardstatement-label Hazard statement label element. hazardstatement-<type>-label Label for hazard statement elements with @type. index Index title. note Note element with @type note or without @type. note-label Label for note elements.
```

## note-&lt;type&gt;

Note element with @type. Type values are:

- note
- tip
- fastpath
- restriction
- important
- remember
- attention
- caution
- notice
- danger
- warning
- trouble
- other

To add an image to a note, use the background-image property.

```
style: note-other:
```

```
background-image: legal.svg
```

h&lt;n&gt;

background-repeat: no-repeat # image width plus padding padding-start: 60pt + 1em # image width plus parent indentation

- start-indent: 60pt + from-parent(start-indent) note-&lt;type&gt;-label Label for note elements with @type. · content - Content template. ol Ordered list. parml Parameter list element. part Part title. · title-numbering: 'true' | 'false' part-toc Part table of contents. · maximum-level: &lt;n&gt; - Number of TOC levels to show part-toc-chapter Bookmap chapter TOC entry in part TOC. part-toc-&lt;n&gt; TOC entry in part TOC. &lt;n&gt; is a number ranging from 1 to 6, representing each of the six TOC entry levels. pd Parameter definition element within a parameter list entry. plentry Parameter list entry element. pre Preformatted element. pt Parameter term element within a parameter list entry. section Section element. section-title Section element title. shortdesc Short description and abstract styles. table Table element. · caption-number: 'chapter' | 'document' - Number figures with chapter prefix or use whole document numbering. · caption-position: 'before' | 'after' - Place figure caption before or after figure. · table-continued: 'true' | 'false' - Output "table continued" when table breaks across pages. table-caption Table caption. · content: content-template - Contents of table caption. Supported fields are: · number: caption number · title: caption contents

table-header Table header row task-labels Boolean key to generate default section labels for tasks. toc

Table of contents. · maximum-level: &lt;n&gt; - Number of TOC levels to show

toc-appendix Bookmap appendix TOC entry. toc-chapter Bookmap chapter TOC entry. toc-part Bookmap part TOC entry. toc-&lt;n&gt; TOC entry in main TOC. &lt;n&gt; is a number ranging from 1 to 6, representing each of the six TOC entry levels. ul

Unordered list.

## Inline styles

The presentation of inline elements can be adjusted by setting style keys. Inline keys support styling properties from XSL fo:inline and XSL extensions. Inline keys apiname API name element. b Bold highlighting element. cmdname Comment name element. codeph Code phrase element. delim Syntax delimiter character element. filepath File path element. fragment Syntax fragment element. fragref Syntax fragment reference element. groupchoice Group choice element. groupcomp Group composite element. groupseq Group sequence element. i Italic highlighting element. keyword Keyword element. kwd Syntax keyword element. line-through Strikethrough highlighting element.

link Link elements.

- link-url: 'true' | 'false' - Output URL for external links after explicitly defined link text. Defaults to false.
- link-page-number: 'true' | 'false' - Generate page number reference after link text. Defaults to true.
- content: content-template - Link text template. Supported fields are:
- link-text: link text
- pagenum: page number reference

link-external External link elements.

- content: content-template - Link text template. Supported fields are:
- link-text: link text
- url: link URL

markupname Named markup token element. menucascade Menu cascade element used to document a series of menu choices.

- separator-content: content-template - Separator between uicontrol elements, defaults to "&gt;".

numcharref XML character reference element. oper Syntax operator element. option Option element. overline Overline highlighting element. parameterentity XML parameter entity element. parmname Parameter name element. repsep Syntax repeat separator character element. screen Screen element. sep Syntax separator character element. shortcut Keyboard shortcut element. sub Subscript highlighting element. sup Superscript highlighting element. synblk Syntax block element. synnote Syntax note element. synnoteref Syntax note reference element. synph Syntax phrase element. syntaxdiagram

```
Syntax diagram element. systemoutput System output element. term Term element. textentity XML text entity element. tm Trademark element. · symbol-scope: 'always' | 'chapter' | 'never' - Output trademark symbol always, once per chapter, or never. tt Teletype highlighting element. u Underline highlighting element. uicontrol User interface control element. userinput User input element. var Syntax variable element. varname Variable name element. wintitle Window or dialog title element. xmlatt XML attribute element. xmlelement XML element element. xmlnsname XML namespace name element. xmlpi
```

XML processing instruction element.

## Variables

Theme key values can use variables to reference settings in other keys. Any previously defined key can be referenced in the value of another key.

Variable references are text values that start with a dollar sign ($). Variable declarations are normal keys where the name of the key is a concatenated value of flattened key names separated with a hyphen (-).

The example below shows how to set a custom color value and header font, and point to those values in style keys.

```
brand: primary-color: orange font: header: Helvetica style: topic: color: $brand-primary-color font-family: $brand-font-header
```

## Extending themes

A theme can extend another theme using the extends key.

If the value is default, it resolves to the built-in default theme. Otherwise the value of extends is a relative path from the current theme file to the theme being extended. If a theme doesn't have an extends key, default PDF2 plug-in styles are used.

base.yaml

```
brand: primary-color: orange page: size: A4
```

```
product/theme.yaml
```

```
extends: ../base.yaml page: size: Letter style: topic:
```

```
color: $brand-primary-color
```

## Syntactic sugar

Theme files can use syntactic sugar to make them easier to read and write. When theme files are read, any shorthand keys are "desugared" to their more verbose equivalents before they are passed to the stylesheet generator.

## Content

The authoring format of the content key is a DSL that supports field and variable references mixed with text.

You can reference DITA-OT variables by name by prefixing them with the number sign # and wrapping them in braces { }. For example:

```
content: '{#copyright} {year} ACME Corporation'
```

desugars to

```
content: - kind: variable value: copyright - kind: text value: ' ' - kind: field value: year - kind: text value: ' ACME Corporation'
```

which would result in a line like this:

```
© 2022 ACME Corporation
```

## Page dimensions

When page dimensions are defined using the size and orientation keys, they are desugared to width and height keys using a mapping table for known page sizes.

```
page: size: A4
```

desugars to

```
page: width: 210mm height: 297mm
```

## Header and footer

Style keys for header and footer are collected under the odd and even keys.

```
header: color: silver odd: font-weight: bold
```

desugars to

```
header: odd: font-weight: bold color: silver even: color: silver
```

## Topic titles

Style keys h1, h2, h3, h4, h5, and h6 are desugared to topic, topic-topic, topic-topictopic, topic-topic-topic-topic, topic-topic-topic-topic-topic, and topic-topictopic-topic-topic-topic, respectively.

```
style: h2: font-weight: bold
```

desugars to

```
header: topic-topic:
```

```
font-weight: bold
```

## Examples

Theme files can be written in either JSON or YAML format. The docsrc/samples/themes folder in the DITA-OT installation directory provides several examples.

Note: The examples provided here are all in YAML format, which is generally more compact and readable than JSON.

The YAML theme file used to produce the PDF output for the DITA-OT documentation is included in the installation directory as dita-ot-dir/docsrc/samples/themes/dita-otdocs-theme.yaml.

The examples below include excerpts from this theme that show common customizations. You can adapt these examples for your own requirements.

Tip: For an overview of the elements and other settings that the theme plug-in supports, see Styles on page 56, Page settings on page 51, Header and footer on page 51, and Variables on page 62.

## Setting custom colors

Like in CSS or Sass, you can use Variables on page 62 to define brand colors and other shared values, and re-use these them in other Styles on page 56 using semantic references such as $brand-color-primary.

```
brand: ··color: ····inverse:·'#e9ecef' ····links:·'#3563ab' ····note: ······background: ········attention:·'#fff3cd' ········caution:·'#f8d7da' ········info:·'#dce4f0' ········tip:·'#d1e7dd' ····primary:·'#1d365d' ····secondary:·'#6c757d' ····tertiary:·'#bac8d1' ····xml-domain:·'#639'
```

Figure 3: Color variables in dita-ot-dir/docsrc/samples/themes/dita-ot-docstheme.yaml

The primary and secondary brand colors defined above are used in the examples below under Setting up headers and footers on page 66 and Adding an image to the cover page on page 67. The theme sample also defines custom brand colors for links, note backgrounds, and XML domain markup.

## Defining custom font stacks

You can also use Variables on page 62 to specify a prioritized list of one or more font family names and reference these values in the font-family property of other style keys.

```
pdf2: ··font: ····monospaced:·'Courier·New,·Courier,·Arial·Unicode·MS,·Tahoma,·Batang,·SimSun' ····sans:·'Helvetica,·Arial·Unicode·MS,·Tahoma,·Batang,·SimSun' ····serif:·'Times·New·Roman,·Times,·Arial·Unicode·MS,·Tahoma,·Batang,·SimSun'
```

Figure 4: Font families in dita-ot-dir/docsrc/samples/themes/dita-ot-docstheme.yaml

This theme uses the default font stacks from the default org.dita.pdf2 plug-in, but the same approach can be used to define other font families as required by your corporate identity.

The font variables defined here under the pdf2 prefix could just as well be added to the brand key, or under a company name prefix and re-used elsewhere with references such as $company-font-sans.

## Defining page sizes

Page settings on page 51 include page size, orientation, and margins.

```
page: ··mirror-margins:·true ··size:·PA4
```

Figure 5: Page settings in dita-ot-dir/docsrc/samples/themes/dita-ot-docstheme.yaml

The DITA-OT documentation theme uses the PA4 page size, a 21 × 28 cm transitional format suitable for printing on both A4 and US Letter paper.

The mirror-margins key sets up facing pages for double-sided documents, so the margins of the left page are a mirror image of those on the right.

## Extending and overriding themes

You can extend one theme with another. The samples in the DITA-OT installation directory include additional theme files that can be used to override the PA4 page size in the documentation theme with either A4 or Letter.

```
#·Sample·PDF·theme·that·changes·page·size·for·printing·on·A4·paper extends:·./dita-ot-docs-theme.yaml page: ··size:·A4
```

Figure 6: Switching page size to A4 with dita-ot-dir/docsrc/samples/themes/ditaot-docs\_A4.yaml

```
#·Sample·PDF·theme·that·changes·page·size·for·printing·on·US·Letter·paper extends:·./dita-ot-docs-theme.yaml page: ··size:·Letter
```

Figure 7: Switching page size to Letter with dita-ot-dir/docsrc/samples/themes/ dita-ot-docs\_Letter.yaml

When one of these theme extensions is passed to the dita command via the --theme option, the page-size value in the extending theme takes precedence over the original value in dita-ot-docs-theme.yaml.

If you add any new keys to a theme extension, they will be overlaid onto the keys from the extended theme.

## Setting up headers and footers

The documentation theme includes sample customizations to adjust the content of the running headers and footers that appear on each page.

```
header: ··color:·$brand-color-secondary ··display-align:·before ··end-indent:·10mm ··even: ····content:·'{part-title}' ····text-align:·start ··font-family:·$pdf2-font-sans ··odd: ····content:·'{chapter-title}' ····text-align:·end ··padding-after:·6pt ··padding-before:·12pt ··start-indent:·10mm
```

## Figure 8: Formatting headers and running content in dita-ot-dir/docsrc/samples/ themes/dita-ot-docs-theme.yaml

These settings use the secondary brand color for page headers (as defined above under Setting custom colors on page 65), the sans-serif font families defined above under Defining custom font stacks on page 65, and position the content with indentation and padding.

```
footer: ··color:·$brand-color-secondary ··end-indent:·10mm ··even: ····content:·'{folio}' ····font-weight:·bold ····text-align:·start ··font-family:·$pdf2-font-sans ··odd: ····content:·'{folio}' ····font-weight:·bold ····text-align:·end ··padding-after:·12pt ··padding-before:·6pt ··start-indent:·10mm
```

Figure 9: Formatting footers and page numbers in dita-ot-dir/docsrc/samples/ themes/dita-ot-docs-theme.yaml

These settings use the {folio} field to place the current page number on the outside edges of each page footer. The content key may include combinations of static text, or reference variables using curly braces. For details on the available options, see Header and footer on page 51 and Variables on page 62.

## Adding an image to the cover page

The cover and cover-title Styles on page 56 can be used to add a background image and adjust the formatting and placement of the document title.

```
cover: ··background-image:·dita-ot-logo-inverse.svg ··background-repeat:·no-repeat ··height:·25.7cm cover-title: ··color:·$brand-color-primary ··font-size:·36pt ··font-weight:·bold ··line-height:·1.5 ··space-before:·195mm
```

Figure 10: Cover page settings in dita-ot-dir/docsrc/samples/themes/dita-otdocs-theme.yaml

The DITA-OT documentation theme references a background image stored in the same folder as the theme file, and places the title at the bottom of the page by setting the spacebefore property for the cover-title.

Tip: The latest version of the documentation theme is available on GitHub: dita-ot-docstheme.yaml.

## Part II

## Reference

## Topics:

- DITA Open Toolkit Architecture
- DITA specification support
- Extension point reference
- Markdown formats
- License Information
- DITA and DITA-OT resources

The Reference topics provide more advanced information about the DITA-OT architecture, OASIS specification support, and licensing.

## Chapter 6

## DITA Open Toolkit Architecture

## Topics:

- Processing structure
- Map-first pre-processing
- Processing modules
- Processing order
- Store API - Processing in memory
- Pre-processing modules
- HTML-based processing modules
- PDF processing modules

DITA Open Toolkit is an open-source implementation of the OASIS specification for the Darwin Information Typing Architecture. The toolkit uses Ant, XSLT, and Java to transform DITA content (maps and topics) into different deliverable formats.

## Related information

Looking under the hood of the DITA Open Toolkit Participate in a deeper, more technical dive with the primary DITA-OT developer. This session will cover the pre-processing architecture of the DITA-OT and information about the output transformations.

## Processing structure

DITA-OT implements a multi-stage, map-driven architecture to process DITA content. Each stage in the process examines some or all of the content; some stages result in temporary files that are used by later steps, while others stages result in updated copies of the DITA content. Most of the processing takes place in a temporary working directory; the source files themselves are never modified.

DITA-OT is designed as a pipeline. Most of the pipeline is common to all output formats; it is known as the pre-processing stage. In general, any DITA process begins with this common set of pre-processing routines.

Once the pre-processing is completed, the pipeline diverges based on the requested output format. Some processing is still common to multiple output formats; for example, Eclipse Help and HTML Help both use the same routines to generate XHTML topics, after which the two pipelines branch to create different sets of navigation files.

The following image illustrates how the pipeline works for several common output formats: PDF, Eclipse Help, HTML Help, XHTML, and HTML5.

Note: Other output formats may implement additional processing steps.

Figure 11: Diagram of some possible paths through the transformation pipeline

<!-- image -->

## Map-first pre-processing

DITA-OT provides a map-first pre-processing option as an alternative to the default preprocess operation. The method, which was introduced in DITA-OT 2.5 as an experimental feature, has since been improved and is ready for use in production scenarios.

Map-first pre-processing provides the same functionality as the default preprocess, but takes a different approach.

Whereas the default pre-processing routine handles both maps and topics at the same time, often switching back and forth between map operations and topic operations, the map-first approach only begins processing topics after nearly all map processing is complete. This simplifies the processing logic and creates cleaner module responsibilities, which makes it easier to process only those topics that are actually referenced after filtering, for example, or to only process the map to validate the map structure.

The current pre-processing architecture was established during the DITA 1.0 era when there were fewer DITA features that operated on the map level. Initially, the difference between processing modes was not that great. DITA 1.2 and 1.3 introduced many more map-level features, such as keys and key scopes, that make it difficult to reliably work with topics before all map features have been resolved.

The original pre-processing operation already handles many map operations first, but this was not the original design and requires regular refactoring to handle edge cases. The new map-first pre-processing is designed with this model in mind, improving the overall processing flow and making it more formal about the map-first model. The new model also takes advantage of hashed topic file names in the temporary directory, which simplifies many processing steps, and is better able to handle topics referenced outside of the map directory (that case has resulted in a variety of issues with the original model).

As of DITA-OT 4.2, the map-first pre-processing pipeline also supports additional subject scheme features.

Note: The map-first pre-processing option is enabled by default in DITA-OT 3.0 for PDF and HTML Help. These formats were chosen because they generate a compiled result file, so temporarily hashed file names should all be invisible to the build. After further testing and feedback, the new option has been enabled for HTML5 output as of DITA-OT 4.2.

## How to use map-first pre-processing

To use (or test) map-first pre-processing, call the preprocess2 Ant target in your custom transformation types instead of the preprocess target.

For example, if you have a custom HTML5 transformation type named "myhtml", then you may have a plug-in extension that looks this:

```
<!-- Simple variant: set properties and call default HTML5 -->
```

```
<target name="dita2myhtml" depends="myhtml.init,dita2html5"/>
```

This type of extension is quite common, and is used to set default properties for your environment followed by a normal build to use those properties. As of DITA-OT 4.2, this approach will inherit the map-first pre-processing routine from the HTML5 transformation.

In earlier versions, you'd need to replace dita2html5 with the normal HTML5 steps, swapping out preprocess for preprocess2:

```
1 <!--·Simple·variant:·set·properties·and·call·default·HTML5·--> 2 <target·name="dita2myhtml"· 3 ········depends="myhtml.init, 4 ·················html5.init, 5 ·················build-init, 6 ·················preprocess2, 7 ·················html5.topic, 8 ·················html5.map, 9 ·················html5.css"/>
```

Note: If you use this simple method for customized PDF or HTML Help builds, you will automatically be using preprocess2.

Some custom transformation types already require you to repeat the default dependencies, in which case you should already call preprocess directly, as in the following:

```
1 <!--·More·complex·variant:·add·processing·steps·to·default·HTML5·--> 2 <target·name="dita2myhtml" 3 ········depends="myhtml.init, 4 ·················build-init, 5 ·················preprocess, 6 ·················local-extensions-after-preprocess, 7 ·················html5.topic, 8 ·················html5.map, 9 ·················html5.css"/>
```

In such cases, the modification is much easier - simply add a 2 to the existing preprocess target.

## How to test in a production environment

In some cases, you may be responsible for maintaining transformation types that are actually run by many people on your team or around a company. In this case, you likely need to maintain your existing transformation types based on the backwards-compatible preprocess modules, but also want to provide your colleagues with a way to test their own documents using preprocess2.

There are several ways to do this. One fairly straightforward approach would be to create a new custom transformation type that is exactly the same, except for pre-processing. For example, if you have a local HTML variant called myhtml as above, instead of modifying that transformation directly, you could create a second transformation type called myhtml-beta that provides exactly the same support, but with the new map-first pre-processing:

```
1 <!--·Original·"myhtml"·is·not·modified,·used·for·production·--> 2 <target·name="dita2myhtml5"·depends="myhtml.init,dita2html5"/> 3 4 <!--·"myhtml-beta"·used·to·test·and·provide·feedback·on·preprocess2·--> 5 <target·name="dita2myhtml-beta"· 6 ········depends="myhtml.init, 7 ·················html5.init, 8 ·················build-init, 9 ·················preprocess2, 10 ·················html5.topic, 11 ·················html5.map, 12 ·················html5.css"/>
```

## Known limitations

The internal extension points that run before or after individual steps in the original preprocess pipeline (preprocess.*.pre/preprocess.*.post) are not available in the newer map-first pre-processing pipeline (preprocess2), which is used in the PDF and HTML Help transformations as of DITA-OT 3.0, and in HTML5 and Normalized DITA output as of DITA-OT 4.2.

## Related information

```
We shall call it preprocess2
```

Overview of preprocess2, the replacement module for the original preprocessing routines. This session explains the new approach, why we developed it, and why should you care.

## Processing modules

The DITA-OT processing pipeline is implemented using Ant. Individual modules within the Ant script are implemented in either Java or XSLT, depending on such factors as performance or requirements for customization. Virtually all Ant and XSLT modules can be extended by adding a plug-in to the toolkit; new Ant targets may be inserted before or after common processing, and new rules may be imported into common XSLT modules to override default processing.

## XSLT modules

The XSLT modules use shell files. Typically, each shell file begins by importing common rules that apply to all topics. This set of common processing rules may in turn import additional common modules, such as those used for reporting errors or determining the document locale. After the common rules are imported, additional imports can be included in order to support processing for DITA specializations.

For example, XHTML processing is controlled by the xsl/dita2xhtml.xsl file. The shell begins by importing common rules that are applicable to all general topics: xslhtml/ dita2htmlImpl.xsl. After that, additional XSLT overrides are imported for specializations that require modified processing. For example, an override for reference topics is imported in order to add default headers to property tables. Additional modules are imported for tasks, for the highlighting domain, and for several other standard specializations. After the standard XSLT overrides occur, plug-ins may add in additional processing rules for local styles or for additional specializations.

## Java modules

Java modules are typically used when XSLT is a poor fit, such as for processes that make use of standard Java libraries (like those used for index sorting). Java modules are also used in many cases where a step involves copying files, such as the initial process where source files are parsed and copied to a temporary processing directory.

## Processing order

The order of processing is often significant when evaluating DITA content. Although the DITA specification does not mandate a specific order for processing, DITA-OT has determined that performing filtering before conref resolution best meets user expectations. Switching the order of processing, while legal, may give different results.

The DITA-OT project has found that filtering first provides several benefits. Consider the following sample that contains a &lt;note&gt; element that both uses conref and contains a @product attribute:

&lt;note conref="documentA.dita#doc/note" product="MyProd"/&gt;

If the @conref attribute is evaluated first, then documentA must be parsed in order to retrieve the note content. That content is then stored in the current document (or in a representation of that document in memory). However, if all content with product="MyProd" is filtered out, then that work is all discarded later in the build.

If the filtering is done first (as in DITA-OT), this element is discarded immediately, and documentA is never examined. This provides several important benefits:

- Time is saved by discarding unused content as early as possible; all future steps can load the document without this extra content.

- Additional time is saved case by not evaluating the @conref attribute; in fact, documentA does not even need to be parsed.
- Any user reproducing this build does not need documentA. If the content is sent to a translation team, that team can reproduce an error-free build without documentA; this means documentA can be kept back from translation, preventing accidental translation and increased costs.

If the order of these two steps is reversed, so that conref is evaluated first, it is possible that results will differ. For example, in the code sample above, the @product attribute on the reference target will override the product setting on the referencing note. Assume that the referenced &lt;note&gt; element in documentA is defined as follows:

&lt;note id="note" product="SomeOtherProduct"&gt;This is an important note!&lt;/note&gt;

A process that filters out product="SomeOtherProduct" will remove the target of the original conref before that conref is ever evaluated, which will result in a broken reference. Evaluating conref first would resolve the reference, and only later filter out the target of the conref. While some use cases can be found where this is the desired behavior, benefits such as those described above resulted in the current processing order used by DITA-OT.

## Store API - Processing in memory

DITA-OT originally assumed resources would be available on disk and available from file paths. Recent versions added URI input, so HTTPS resources could be used, but temporary and output resources were still file-based. DITA-OT 3.6 introduces a new Store API that can process temporary resources in memory instead of writing them to disk.

The Store API (org.dita.dost.store.Store) is a Java abstraction over temporary file operations. So for example instead of reading resources directly with FileInputStream, the Store API provides operations for this. This abstraction allows implementations of the Store API to choose how they handle resources, enables optimizations or non-file-based storage. Since DITA-OT processes a lot of XML data, the Store API offers operations for XML processing directly. For example, a read method to directly get a DOM Document, instead of opening a file stream manually, parsing it with an XML parser, and getting the Document instance from the parser.

The Store API is extendable using Java's Resource Loader with the org.dita.dost.store.StoreBuilder service. This is a builder interface to get named Store instances ("a Store").

## Stream Store for file-based processing

This Store could also be a File Store, since it uses disk and local files for temporary resources. This is the traditional DITA-OT implementation, where temporary XML files are stored under the dita.temp.dir path.

The Stream Store is activated by setting the store-type parameter to file.

Note: To ensure backwards compatibility, the file Store is the default setting in DITA-OT 3.6.

## Cache Store for in-memory processing

This Store is an in-memory Store, that keeps all temporary resources in memory. The name comes from the feature of the Store, that it caches the parsed XML after reading. That is, instead of storing XML as a byte array, it keeps it as a DOM Document or S9api XdmNode. When the same resource is re-read later, it doesn't have to parse it again, only return the parsed document. Resources that are not available in the temporary directory are handled with the Stream Store.

While the Store doesn't write anything to the temporary directory, it will still use URIs where the resources are under the temporary directory. The URIs are simply used for addressing, similarly to URNs. Future releases of DITA-OT may use some other method of addressing, such as a tmp URI scheme.

Tip: As of DITA-OT 3.6, the Cache Store can be activated by setting the store-type parameter to memory.

## Benefits

The initial implementation of the Cache Store is provided in DITA-OT 3.6 as a preview to allow integration partners to test this new feature.

In-memory processing provides performance advantages in I/O bound environments such as cloud computing platforms, where processing time depends primarily on how long it takes to read and write temporary files.

The Store API also makes the Saxon S9api easier to use. It offers an XML document model that is in most cases easier to work with than DOM. The abstraction Store makes it easier to work with XML, so various modules don't need to repeat the same type of XML processing code.

## Caveats

Not all custom plug-ins will work with the Cache Store, because they may assume files are used and expect direct file access for resource operations.

Important: To take advantage of the Store API, custom plug-ins must use DITA-OT XSLT modules in custom &lt;pipeline&gt; elements instead of Ant's built-in &lt;xslt&gt; tasks as recommended in Plug-in coding conventions.

## Pre-processing modules

The pre-processing operation is a set of steps that typically runs at the beginning of every DITA-OT transformation. Each step or stage corresponds to an Ant target in the build pipeline; the preprocess target calls the entire set of steps.

## Generate lists (gen-list)

The gen-list step examines the input files and creates lists of topics, images, document properties, or other content. These lists are used by later steps in the pipeline. This step is implemented in Java.

For example, one list includes all topics that make use of the conref attribute; only those files are processed during the conref stage of the build. The list file name name is derived from the list file property. For example, the conref.list file is generated for "conreffile" and a corresponding list property is provided for each generated list, in this case "conreflist".

The result of this step is a set of several list files in the temporary directory, including dita.list and dita.xml.properties.

| List file property   | List file        | Usage   |
|----------------------|------------------|---------|
| canditopicsfile      | canditopics.list |         |

| List file property                              | List file                                       | Usage                                                                                                                                   |
|-------------------------------------------------|-------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| conreffile                                      | conref.list                                     | Documents that contain conref attributes that need to be resolved in preprocess.                                                        |
| conreftargetsfile                               | conreftargets.list                              |                                                                                                                                         |
| copytosourcefile                                | copytosource.list                               |                                                                                                                                         |
| flagimagefile                                   | flagimage.list                                  |                                                                                                                                         |
| fullditamapandtopicfilefullditamapandtopic.list | fullditamapandtopicfilefullditamapandtopic.list | All of the ditamap and topic files that are referenced during the transformation. These may be referenced by href or conref attributes. |
| fullditamapfile                                 | fullditamap.list                                | All of the ditamap files in dita.list                                                                                                   |
| fullditatopicfile                               | fullditatopic.list                              | All of the topic files in dita.list                                                                                                     |
| hrefditatopicfile                               | hrefditatopic.list                              | All of the topic files that are referenced with an href attribute                                                                       |
| hreftargetsfile                                 | hreftargets.list                                | Link targets                                                                                                                            |
| htmlfile                                        | html.list                                       | Resource files                                                                                                                          |
| imagefile                                       | image.list                                      | Image files that are referenced in the content                                                                                          |
| outditafilesfile                                | outditafiles.list                               |                                                                                                                                         |
| resourceonlyfile                                | resourceonly.list                               |                                                                                                                                         |
| subjectschemefile                               | subjectscheme.list                              |                                                                                                                                         |
| subtargetsfile                                  | subtargets.list                                 |                                                                                                                                         |
| tempdirToinputmapdir.relative.value             | tempdirToinputmapdir.relative.value             |                                                                                                                                         |
| uplevels                                        | uplevels                                        |                                                                                                                                         |
| user.input.dir                                  | user.input.dir                                  | Absolute input directory path                                                                                                           |
| user.input.file.listfile                        | user.input.file.listfile                        | Input file list file                                                                                                                    |
| user.input.file                                 | user.input.file                                 | Input file path, relative to the input directory                                                                                        |

## Debug and filter (debug-filter)

The debug-filter step processes all referenced DITA content and creates copies in a temporary directory. As the DITA content is copied, filtering is performed, debugging information is inserted, and table column names are adjusted. This step is implemented in Java.

The following modifications are made to the DITA source:

- If a DITAVAL file is specified, the DITA source is filtered according to the entries in the DITAVAL file.
- Debug information is inserted into each element using the @xtrf and @xtrc attributes. The values of these attributes enable messages later in the build to reliably indicate the original source of the error. For example, a message might trace back to the fifth &lt;ph&gt;

- element in a specific DITA topic. Without these attributes, that count might no longer be available due to filtering and other processing.
- The table column names are adjusted to use a common naming scheme. This is done only to simplify later conref processing. For example, if a table row is pulled into another table, this ensures that a reference to "column 5 properties" will continue to work in the fifth column of the new table.

## Resolve map references (mapref)

The mapref step resolves references from one DITA map to another. This step is implemented in XSLT.

Maps reference other maps by using the following sorts of markup:

```
<topicref href="other.ditamap" format="ditamap"/> ...
```

```
<mapref href="other.ditamap"/>
```

As a result of the mapref step, the element that references another map is replaced by the topic references from the other map. Relationship tables are pulled into the referencing map as a child of the root element (&lt;map&gt; or a specialization of &lt;map&gt;).

## Branch filtering (branch-filter)

The branch-filter step filters topics using DITAVAL files defined in the map.

## Resolve key references (keyref)

The keyref step examines all the keys that are defined in the DITA source and resolves the key references. Links that make use of keys are updated so that any @href value is replaced by the appropriate target; key-based text replacement is also performed. This step is implemented in Java.

## Copy topics (copy-to)

The copy-to step makes a copy of original topic resources to new resources defined by the @copy-to attribute.

## Conref push (conrefpush)

The conrefpush step resolves "conref push" references to render the content of the referencing element before, after, or in place of the referenced element. This step only processes documents that use conref push or that are updated due to the push action. This step is implemented in Java.

## Resolve content references (conref)

The conref step resolves content references, processing only the DITA maps or topics that use the @conref attribute. This step is implemented in XSLT.

The values of the @id attribute on referenced content are changed as the elements are pulled into the new locations. This ensures that the values of the @id attribute within the referencing topic remain unique.

If an element is pulled into a new context along with a cross reference that references the target, both the values of the @id and @xref attributes are updated so that they remain valid in the new location. For example, a referenced topic might include a section as in the following example:

```
1 <topic·id="referenced_topic"> 2 ··<title>...</title>
```

- 3 ··&lt;body&gt;

```
4 ····<section·id="sect"> 5 ······<title>Sample·section</title> 6 ······<p>Figure·<xref·href="#referenced_topic/fig"/>· 7 ········contains·a·code·sample·that·demonstrates·...·.</p> 8 ······<fig·id="fig"> 9 ········<title>Code·sample</title> 10 ········<codeblock>....</codeblock> 11 ······</fig> 12 ····</section> 13 ··</body> 14 </topic>
```

Figure 12: Referenced topic that contains a section and cross reference

When the section is referenced using a @conref attribute, the value of the @id attribute on the &lt;fig&gt; element is modified to ensure that it remains unique in the new context. At the same time, the &lt;xref&gt; element is also modified so that it remains valid as a local reference. For example, if the referencing topic has an @id set to "new\_topic", then the conrefed element may look like this in the intermediate document &lt;section&gt;.

```
1 <section·id="sect"> 2 ··<title>Sample·section</title> 3 ··<p>Figure·<xref·href="#new_topic/d1e25"/>·contains·a·code·sample 4 ····that·demonstrates·...·.</p> 5 ··<fig·id="d1e25"> 6 ····<title>Code·sample</title> 7 ····<codeblock>....</codeblock> 8 ··</fig> 9 </section>
```

Figure 13: Resolved conrefed &lt;section&gt; element after the conref step

In this case, the value of the @id attribute on the &lt;fig&gt; element has been changed to a generated value of "d1e25". At the same time, the &lt;xref&gt; element has been updated to use that new generated ID, so that the cross reference remains valid.

## Filter conditional content (profile)

The profile step removes content from topics and maps based on the rules in DITAVAL files or the @print attribute setting. Output can differ based on when filtering is done.

## Resolve topic fragments and code references (topic-fragment)

The topic-fragment step expands content references to elements in the same topic and resolves references made with the &lt;coderef&gt; element. This step is implemented in SAX pipes.

Content references to elements in the same topic are defined via same-topic fragments such as #./ID in URIs.

The &lt;coderef&gt; element is used to reference code stored externally in non-XML documents. During the pre-processing step, the referenced content is pulled into the containing &lt;codeblock&gt; element.

## Related reference

Extended codeblock processing on page 99

DITA-OT provides additional processing support beyond that which is mandated by the DITA specification. These extensions can be used to define character encodings or line ranges for code references, normalize indentation, add line numbers or display whitespace characters in code blocks.

## Chunk topics (chunk)

The chunk step breaks apart and assembles referenced DITA content based on the @chunk attribute in maps. This step is implemented in Java.

DITA-OT has implemented processing for the following values of the @chunk attribute:

- select-topic
- select-document
- select-branch
- by-topic
- by-document
- to-content
- to-navigation

## Related information

[DITA 1.3 specification: Chunking](https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/chunking.html)

## Move metadata (move-meta-entries) and pull content into maps (mappull)

The move-meta-entries step pushes metadata back and forth between maps and topics. For example, index entries and copyrights in the map are pushed into affected topics, so that the topics can be processed later in isolation while retaining all relevant metadata. This step is implemented in Java.

Note: As of DITA-OT 2.2, the move-meta-entries and mappull steps have been merged. The mappull step has been moved into move-meta-entries.

The mappull step pulls content from referenced topics into maps, and then cascades data within maps. This step is implemented in XSLT.

The mappull step makes the following changes to the DITA map:

- Titles are pulled from referenced DITA topics. Unless the @locktitle attribute is set to "yes", the pulled titles replace the navigation titles specified on the &lt;topicref&gt; elements.
- The &lt;linktext&gt; element is set based on the title of the referenced topic, unless it is already specified locally.
- The &lt;shortdesc&gt; element is set based on the short description of the referenced topic, unless it is already specified locally.
- The @type attribute is set on &lt;topicref&gt; elements that reference local DITA topics. The value of the @type attribute is set to value of the root element of the topic; for example, a &lt;topicref&gt; element that references a task topic is given a @type attribute set to "task"".
- Attributes that cascade, such as @toc and @print, are made explicit on any child &lt;topicref&gt; elements. This allows future steps to work with the attributes directly, without reevaluating the cascading behavior.

## Map-based linking (maplink)

This step collects links based on a map and moves those links into the referenced topics. The links are created based on hierarchy in the DITA map, the @collection-type attribute, and relationship tables. This step is implemented in XSLT and Java.

The maplink module runs an XSLT stylesheet that evaluates the map; it places all the generated links into a single file in memory. The module then runs a Java program that pushes the generated links into the applicable topics.

## Pull content into topics (topicpull)

The topicpull step pulls content into &lt;xref&gt; and &lt;link&gt; elements. This step is implemented in XSLT.

If an &lt;xref&gt; element does not contain link text, the target is examined and the link text is pulled. For example, a reference to a topic pulls the title of the topic; a reference to a list item pulls the number of the item. If the &lt;xref&gt; element references a topic that has a short description, and the &lt;xref&gt; element does not already contain a child &lt;desc&gt; element, a &lt;desc&gt; element is created that contains the text from the topic short description.

The process is similar for &lt;link&gt; elements. If the &lt;link&gt; element does not have a child &lt;linktext&gt; element, one is created with the appropriate link text. Similarly, if the &lt;link&gt; element does not have a child &lt;desc&gt; element, and the short description of the target can be determined, a &lt;desc&gt; element is created that contains the text from the topic short description.

## Flagging (flag-module)

Beginning with DITA-OT 1.7, flagging support is implemented as a common flag-module pre-processing step. The module evaluates the DITAVAL against all flagging attributes, and adds DITA-OT-specific hints to the topic when flags are active. Any extended transformation type may use these hints to support flagging without adding logic to interpret the DITAVAL.

## Evaluating the DITAVAL flags

Flagging is implemented as a reusable module during the preprocess stage. If a DITAVAL file is not used with a build, this step is skipped with no change to the file.

When a flag is active, relevant sections of the DITAVAL itself are copied into the topic as a sub-element of the current topic. The active flags are enclosed in a pseudo-specialization of the &lt;foreign&gt; element (referred to as a pseudo-specialization because it is used only under the covers, with all topic types; it is not integrated into any shipped document types).

## &lt;ditaval-startprop&gt;

When any flag is active on an element, a &lt;ditaval-startprop&gt; element will be created as the first child of the flagged element:

&lt;ditaval-startprop class="+ topic/foreign ditaot-d/ditavalstartprop "&gt;

The &lt;ditaval-startprop&gt; element will contain the following:

- If the active flags should create a new style, that style is included using standard CSS markup on the @outputclass attribute. Output types that make use of CSS, such as XHTML, can use this value as-is.
- If styles conflict, and a &lt;style-conflict&gt; element exists in the DITAVAL, it will be copied as a child of &lt;ditaval-startprop&gt;.
- Any &lt;prop&gt; or &lt;revprop&gt; elements that define active flags will be copied in as children of the &lt;ditaval-startprop&gt; element. Any &lt;startflag&gt; children of the properties will be included, but &lt;endflag&gt; children will not.

## &lt;ditaval-endprop&gt;

When any flag is active on an element, a &lt;ditaval-endprop&gt; element will be created as the last child of the flagged element:

&lt;ditaval-endprop class="+ topic/foreign ditaot-d/ditaval-endprop "&gt;

CSS values and &lt;style-conflict&gt; elements are not included on this element.

Any &lt;prop&gt; or &lt;revprop&gt; elements that define active flags will be copied in as children of &lt;ditaval-prop&gt;. Any &lt;startflag&gt; children of the properties will be included, but &lt;endflag&gt; children will not.

## Supporting flags in overrides or custom transformation types

For most transformation types, the &lt;foreign&gt; element should be ignored by default, because arbitrary non-DITA content may not mix well unless coded for ahead of time. If the &lt;foreign&gt; element is ignored by default, or if a rule is added to specifically ignore &lt;ditaval-startprop&gt; and &lt;ditaval-endprop&gt;, then the added elements will have no impact on a transform. If desired, flagging support may be integrated at any time in the future.

The processing described above runs as part of the common preprocess, so any transform that uses the default preprocess will get the topic updates. To support generating flags as images, XSLT-based transforms can use default fallthrough processing in most cases. For example, if a paragraph is flagged, the first child of &lt;p&gt; will contain the start flag information; adding a rule to handle images in &lt;ditaval-startprop&gt; will cause the image to appear at the start of the paragraph content.

In some cases fallthrough processing will not result in valid output; for those cases, the flags must be explicitly processed. This is done in the XHTML transform for elements like &lt;ol&gt;, because fallthrough processing would place images in between &lt;ol&gt; and &lt;li&gt;. To handle this, the code processes &lt;ditaval-startprop&gt; before starting the element, and &lt;ditavalendprop&gt; at the end. Fallthrough processing is then disabled for those elements as children of &lt;ol&gt;.

## Example DITAVAL

Assume the following DITAVAL file is in use during a build. This DITAVAL will be used for each of the following content examples.

```
1 <?xml·version="1.0"·encoding="UTF-8"?> 2 <val> 3 ··<!--·Define·what·happens·in·the·case·of·conflicting·styles·--> 4 ··<style-conflict·background-conflict-color="red"/> 5 6 ··<!--·Define·two·flagging·properties·that·give·styles·(no·image)·--> 7 ··<prop·action="flag"·att="audience"·style="underline"·val="user" 8 ········backcolor="green"/> 9 ··<prop·action="flag"·att="platform"·style="overline"·val="win" 10 ········backcolor="blue"/> 11 12 ··<!--·Define·a·property·that·includes·start·and·end·image·flags·--> 13 ··<prop·action="flag"·att="platform"·val="linux"·style="overline" 14 ········backcolor="blue"> 15 ····<startflag·imageref="startlin.png"> 16 ······<alt-text>Start·linux</alt-text></startflag> 17 ····<endflag·imageref="endlin.png"> 18 ······<alt-text>End·linux</alt-text></endflag> 19 ··</prop> 20 21 ··<!--·Define·a·revision·that·includes·start·and·end·image·flags·--> 22 ··<revprop·action="flag"·style="double-underline"·val="rev2"> 23 ····<startflag·imageref="start_rev.gif"> 24 ······<alt-text>START</alt-text></startflag> 25 ····<endflag·imageref="end_rev.gif"><alt-text>END</alt-text></endflag> 26 ··</revprop> 27 </val>
```

## Content example 1: Adding style

Now assume the following paragraph exists in a topic. Class attributes are included, as they would normally be in the middle of the preprocess routine; @xtrf and @xtrc are left off for clarity.

```
<p audience="user">Simple user; includes style but no images</p>
```

Based on the DITAVAL above, audience="user" results in a style with underlining and with a green background. The interpreted CSS value is added to @outputclass on &lt;ditavalstartprop&gt;, and the actual property definition is included at the start and end of the element. The output from the flagging step looks like this (with newlines added for clarity, and class attributes added as they would appear in the temporary file):

The resulting file after the flagging step looks like this; for clarity, newlines are added, while @xtrf and @xtrc are removed:

```
1 <p·audience="user"·class="-·topic/p·"> 2 ··<ditaval-startprop 3 ······class="+·topic/foreign·ditaot-d/ditaval-startprop·" 4 ······outputclass="background-color:green;text-decoration:underline;"> 5 ····<prop·action="flag"·att="audience"·style="underline"·val="user" 6 ··········backcolor="green"/> 7 ··</ditaval-startprop> 8 ··Simple·user;·includes·style·but·no·images 9 ··<ditaval-endprop 10 ······class="+·topic/foreign·ditaot-d/ditaval-endprop·"> 11 ····<prop·action="flag"·att="audience"·style="underline"·val="user" 12 ··········backcolor="green"/> 13 ··</ditaval-endprop> 14 </p>
```

## Content example 2: Conflicting styles

This example includes a paragraph with conflicting styles. When the audience and platform attributes are both evaluated, the DITAVAL indicates that the background color is both green and blue. In this situation, the &lt;style-conflict&gt; element is evaluated to determine how to style the content.

```
<p audience="user" platform="win">Conflicting styles (still no images)</p>
```

The &lt;style-conflict&gt; element results in a background color of red, so this value is added to @outputclass on &lt;ditaval-startprop&gt;. As above, active properties are copied into the generated elements; the &lt;style-conflict&gt; element itself is also copied into the generated &lt;ditaval-startprop&gt; element.

The resulting file after the flagging step looks like this; for clarity, newlines are added, while @xtrf and @xtrc are removed:

```
1 <p·audience="user"·platform="win"·class="-·topic/p·"> 2 ··<ditaval-startprop 3 ···········class="+·topic/foreign·ditaot-d/ditaval-startprop·" 4 ···········outputclass="background-color:red;"> 5 ····<style-conflict·background-conflict-color="red"/> 6 ····<prop·action="flag"·att="audience"·style="underline"·val="user" 7 ··········backcolor="green"/> 8 ····<prop·action="flag"·att="platform"·style="overline"·val="win" 9 ··········backcolor="blue"/> 10 ··</ditaval-startprop> 11 12 ··Conflicting·styles·(still·no·images)
```

```
13 14 ··<ditaval-endprop 15 ···········class="+·topic/foreign·ditaot-d/ditaval-endprop·"> 16 ····<prop·action="flag"·att="platform"·style="overline"·val="win" 17 ··········backcolor="blue"/> 18 ····<prop·action="flag"·att="audience"·style="underline"·val="user" 19 ··········backcolor="green"/> 20 ··</ditaval-endprop> 21 </p>
```

## Content example 3: Adding image flags

This example includes image flags for both @platform and @rev, which are defined in DITAVAL &lt;prop&gt; and &lt;revprop&gt; elements.

```
1 <ol·platform="linux"·rev="rev2"> 2 ··<li>Generate·images·for·platform="linux"·and·rev="2"</li> 3 </ol>
```

As above, the &lt;ditaval-startprop&gt; and &lt;ditaval-endprop&gt; nest the active property definitions, with the calculated CSS value on @outputclass. The &lt;ditaval-startprop&gt; drops the ending image, and &lt;ditaval-endprop&gt; drops the starting image. To make document-order processing more consistent, property flags are always included before revisions in &lt;ditaval-startprop&gt;, and the order is reversed for &lt;ditaval-endprop&gt;.

The resulting file after the flagging step looks like this; for clarity, newlines are added, while @xtrf and @xtrc are removed:

```
1 <ol·platform="linux"·rev="rev2"·class="-·topic/ol·"> 2 ··<ditaval-startprop 3 ···········class="+·topic/foreign·ditaot-d/ditaval-startprop·" 4 ···········outputclass="background-color:blue; 5 ························text-decoration:underline; 6 ························text-decoration:overline;"> 7 ····<prop·action="flag"·att="platform"·val="linux"·style="overline" 8 ··········backcolor="blue"> 9 ······<startflag·imageref="startlin.png"> 10 ········<alt-text>Start·linux</alt-text></startflag></prop> 11 ····<revprop·action="flag"·style="double-underline"·val="rev2"> 12 ······<startflag·imageref="start_rev.gif"> 13 ········<alt-text>·</alt-text></startflag></revprop> 14 ··</ditaval-startprop> 15 ··<li·class="-·topic/li·"> 16 ····Generate·images·for·platform="linux"·and·rev="2" 17 ··</li> 18 ··<ditaval-endprop 19 ···········class="+·topic/foreign·ditaot-d/ditaval-endprop·"> 20 ····<revprop·action="flag"·style="double-underline"·val="rev2"> 21 ······<endflag·imageref="end_rev.gif"> 22 ········<alt-text>END</alt-text></endflag></revprop> 23 ····<prop·action="flag"·att="platform"·val="linux"·style="overline" 24 ···················································backcolor="blue"> 25 ······<endflag·imageref="endlin.png"> 26 ········<alt-text>End·linux</alt-text></endflag></prop> 27 ··</ditaval-endprop> 28 </ol>
```

## Map cleanup (clean-map)

The clean-map step removes any elements and attributes that were added to files to support pre-processing.

## Copy related files (copy-files)

The copy-files step copies non-DITA resources to the output directory, such as HTML files that are referenced in a map or images that are referenced by a DITAVAL file. Which files are copied depends on the transformation type.

## HTML-based processing modules

DITA-OT ships with several varieties of HTML output, each of which follows roughly the same path through the processing pipeline. All HTML-based transformations begin with the same call to the pre-processing module, after which they generate HTML files and then branch to create the transformation-specific navigation files.

## Common HTML-based processing

After the pre-processing operation runs, HTML-based builds each run a common series of Ant targets to generate HTML file. Navigation may be created before or after this set of common routines.

After the pre-processing is completed, the following targets are run for all of the HTML-based builds:

- If the args.css parameter is passed to the build to add a CSS file, the copy-css target copies the CSS file from its source location to the relative location in the output directory.
- If a DITAVAL file is used, the copy-revflag target copies the default start- and endrevision flags into the output directory.
- The DITA topics are converted to HTML files. Unless the @chunk attribute was specified, each DITA topic in the temporary directory now corresponds to one HTML file. The dita.inner.topics.xhtml target is used to process documents that are in the map directory (or subdirectories of the map directory). The dita.outer.topics.xhtml target is used to process documents that are outside of the scope of the map, and thus might end up outside of the designated output directory. Various DITA-OT parameters control how documents processed by the dita.outer.topics.xhtml target are handled.

## XHTML processing

After the XHTML files are generated by the common routine, the dita.map.xhtml target is called by the xhtml transformation. This target generates a TOC file called index.html, which can be loaded into a frameset.

## HTML5 processing

After the HTML5 files are generated, the html5 transformation generates a table of contents (ToC) file called index.html, which can be loaded as a cover page or rendered in a navigation sidebar or menu via CSS.

As of DITA-OT 2.2, the nav-toc parameter can be used in HTML5 transformations to embed navigation directly in topics using native HTML5 elements without JavaScript or framesets.

## Eclipse help processing

The eclipsehelp transformation generates XHTML-based output and files that are needed to create an Eclipse Help system plug-in. Once the normal XHTML process has run, the dita.map.eclipse target is used to create a set of control files and navigation files.

Eclipse uses multiple files to control the plug-in behavior. Some of these control files are generated by the build, while others might be created manually. The following Ant targets control the Eclipse help processing:

| dita.map.eclipse.init                        | Sets up various default properties                                                                                                                                                                                                   |
|----------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| dita.map.eclipse.toc                         | Creates the XML file that defines an Eclipse table of contents                                                                                                                                                                       |
| dita.map.eclipse.index                       | Creates the sorted XML file that defines an Eclipse index                                                                                                                                                                            |
| dita.map.eclipse.plugin                      | Creates the plugin.xml file that controls the behavior of an Eclipse plug-in                                                                                                                                                         |
| dita.map.eclipse.plugin.properties           | Creates a Java properties file that sets properties for the plug-in, such as name and version information                                                                                                                            |
| dita.map.eclipse.manifest.file               | Creates a MANIFEST.MF file that contains additional information used by Eclipse                                                                                                                                                      |
| copy-plugin-files                            | Checks for the presence of certain control files in the source directory, and copies those found to the output directory                                                                                                             |
| dita.map.eclipse.fragment.language.initWorks | in conjunction with the dita.map.eclipse.fragment.language.country.init and dita.map.eclipse.fragment.error targets to control Eclipse fragment files, which are used for versions of a plug-in created for a new language or locale |

Several of the targets listed above have matching templates for processing content that is located outside of the scope of the map directory, such as dita.out.map.eclipse.toc.

## HTML Help processing

The htmlhelp transformation creates HTML Help control files. If the build runs on a system that has the HTML Help compiler installed, the control files are compiled into a CHM file.

Once the pre-processing and XHTML processes are completed, most of the HTML Help processing is handled by the following targets:

| dita.map.htmlhelp         | Create the HHP, HHC, and HHK files. The HHK file is sorted based on the language of the map.                                     |
|---------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| dita.htmlhelp.convertlang | Ensures that the content can be processed correctly by the compiler, and that the appropriate code pages and languages are used. |
| compile.HTML.Help         | Attempts to detect the HTML Help compiler. If the compiler is found, the full project is compiled into a single CHM file.        |

## PDF processing modules

The PDF (formerly known as PDF2) transformation process runs the pre-processing routine and follows it by a series of additional targets. These steps work together to create a merged set of content, convert the merged content to XSL-FO, and then format the XSL-FO file to PDF.

The PDF process includes many Ant targets. During a typical conversion from map to PDF, the following targets are most significant.

| map2pdf2                                                                          | Creates a merged file by calling a common Java merge module. It then calls the publish.map.pdf target to do the remainder of the work.                                                    |
|-----------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| publish.map.pdf                                                                   | Performs some initialization and then calls the transform.topic2pdf target to do the remainder of processing.                                                                             |
| transform.topic2pdf                                                               | Converts the merged file to XSL-FO, generates the PDF, and deletes the topic.fo file, unless instructed to keep it.                                                                       |
| The transform.topic2pdf target uses the following targets to perform those tasks: | The transform.topic2pdf target uses the following targets to perform those tasks:                                                                                                         |
| transform.topic2fo                                                                | Convert the merged file to an XSL-FO file. This process is composed of several sub- targets.                                                                                              |
| transform.topic2fo.index                                                          | Runs a Java process to set up index processing, based on the document language. This step generates the file stage1.xml in the temporary processing directory.                            |
| transform.topic2fo.flagging                                                       | Sets up pre-processing for flagging based on a DITAVAL file. This step generates the file stage1a.xml in the temporary processing directory.                                              |
| transform.topic2fo.main                                                           | Does the bulk of the conversion from DITA to XSL-FO. It runs the XSLT-based process that creates stage2.fo in the temporary processing directory                                          |
| transform.topic2fo.i18n                                                           | Does additional localization processing on the FO file; it runs a Java process that converts stage2.fo into stage3.fo, followed by an XSLT process that converts stage3.fo into topic.fo. |
| transform.fo2pdf                                                                  | Converts the topic.fo file into PDF using the specified FO processor (Antenna House, XEP, or Apache FOP).                                                                                 |
| delete.fo2pdf.topic.fo                                                            | Deletes the topic.fo file, unless otherwise specified by setting an Ant property or command-line option.                                                                                  |

## History of the PDF transformation

The DITA Open Toolkit PDF transformation was originally based on a third-party contribution by Idiom Technologies, and is commonly known as the "pdf2" plug-in.

When IBM developed the code that later became DITA-OT, it included only a proof-of-concept PDF transformation. IBM had their own processing chain for producing PDFs from SGML, which they had developed over several decades, so resources were focused primarily on XHTML output and pre-processing.

Since the initial proof-of-concept transformation was not robust enough for production-grade output, companies began to develop their own PDF transformations. One company, Idiom Technologies, made their transformation (known as the "pdf2" transformation) available as open source on 23 February 2006. The Idiom plug-in was initially available as a separatelydownloadable plug-in that could be installed into DITA-OT.

Later the DITA-OT project formally incorporated the Idiom plug-in as a demonstration in the demo/fo directory. Beginning with DITA-OT version 1.5, released 18 December 2009, the "pdf2" code served as the main, supported PDF transformation. (The original PDF transformation was deprecated and renamed "legacypdf".) In DITA-OT version 1.6, the "pdf2" plug-in was moved to plugins/org.dita.pdf2.

The fact that the current PDF transformation was not originally developed in parallel with the other core DITA-OT transformations led to anomalies that often confuse users:

- Elements are often (by default) styled differently in the XHTML and PDF transformations. For example, consider the &lt;info&gt; element in a task topic. In HTML output, this is an inline element; in PDF output, it is a block-level element.
- The auto-generated strings used for localization are different, and so languages that are supported by DITA-OT differ based on whether the XHTML or PDF transformation is used.
- The Idiom plug-in used its own extension mechanism (the Customization folder) to provide overrides to the PDF transformation.
- Before the release of DITA 1.1 (which added support for the indexing domain), Idiom developed an index extension that used a FrameMaker-inspired syntax.

## Chapter 7

## DITA specification support

## Topics:

- DITA 1.2 support
- DITA 1.3 support
- DITA 2.0 preview support
- Implementation-dependent features
- Extended codeblock processing
- DITA features in the documentation

DITA Open Toolkit 4.4 supports all versions of the OASIS DITA specification, including 1.0, 1.1, 1.2, and 1.3.

## DITA 1.2 support

DITA Open Toolkit 4.4 supports the DITA 1.2 specification. While 1.2 is no longer the latest version of DITA, the grammar files (DTD and XML Schema) are still included with DITA-OT and content explicitly created for 1.2 continues to work as intended.

Highlights of DITA 1.2 support in the toolkit include:

- Processing support for all new elements and attributes
- Link redirection and text replacement using @keyref
- New @processing-role attribute in maps to allow references to topics that will not produce output artifacts
- New content reference extensions, including the ability to reference a range of elements, to push content into another topic, and to use keys for resolving a @conref attribute.
- The ability to filter content with controlled values and taxonomies using Subject Scheme Maps
- Processing support for both default versions of task (original, limited task, and the general task with fewer constraints on element order)
- Acronym and abbreviation support with the new &lt;abbreviated-form&gt; element
- New link grouping abilities available with headers in relationship tables
- OASIS Subcommittee specializations from the learning and machine industry domains (note that the core toolkit contains only basic processing support for these, but can be extended to produce related artifacts such as SCORM modules)

To find detailed information about any of these features, see the specification documents at OASIS. The DITA Adoption Technical Committee has also produced several papers to describe individual new features. In general, the white papers are geared more towards DITA users and authors, while the specification is geared more towards tool implementors, though both may be useful for either audience. The DITA Adoption papers can be found from that committee's main web page.

## Related information

## [SCORM Wrapper for DITA to SCORM](https://www.oxygenxml.com/events/2014/dita-ot_day.html#SCORM_wrapper_for_DITA_to_SCORM)

Hal Trent of Comtech will present a SCORM wrapper developed for learning and training output, which could be potentially donated to the DITA-OT. The wrapper incorporates the current DITA to SCORM output and adds a layer of JavaScript with the SCORM API to integrate the output generated from the DITA-OT into an LMS. The wrapper passes test completion status to and from the LMS and provides a much needed output for the learning and training implementation.

DITA 1.2 Specification (XHTML) DITA 1.2 Specification (PDF) DITA 1.2 Specification (DITA source) OASIS DITA Technical Committee

[OASIS DITA Adoption Technical Committee](https://www.oasis-open.org/committees/tc_home.php?wg_abbrev=dita-adoption)

## DITA 1.3 support

DITA Open Toolkit 4.4 provides processing support for the OASIS DITA 1.3 specification. Initial preview support for this specification was added in version 2.0 of the toolkit; version 2.2 extended this foundation to support key scopes and branch filtering along with additional DITA 1.3 features.

Because DITA 1.3 is fully backwards compatible with previous DITA DTDs and schemas, DITA-OT provides the 1.3 materials as the default grammar files for processing. The XML Catalog resolution maps any references for unversioned DITA document types to the 1.3

versions. All processing ordinarily dependent on the 1.0, 1.1, or 1.2 definitions continues to work as usual, and any documents that make use of the newer DITA 1.3 elements or attributes will be supported with specific new processing.

## Major features of DITA 1.3

The following DITA 1.3 features are supported in DITA Open Toolkit.

- Scoped keys supported using DITA 1.3 @keyscope attribute
- Branch filtering using &lt;ditavalref&gt; elements in a map
- Support formatting based on new XML Mention elements, such as adding angle brackets around elements tagged with &lt;xmlelement&gt; and adding @ before attributes tagged with &lt;xmlatt&gt;
- New highlighting elements &lt;line-through&gt; and &lt;overline&gt;
- Support for profiling based on @deliveryTarget attribute
- Support for the new @orient attribute for rotating tables
- Profile (filter or flag) based on groups within profiling attributes
- @keyref and related key referencing attributes supported on &lt;object&gt;
- New in-topic link syntax using . in place of the topic ID: #./figure
- Support for additional new elements, such as the &lt;div&gt; element for grouping
- Support @cascade attribute in maps (processing defaults to the value merge, which is the default cascade operation described by the DITA specification)

Note: For the latest status information on DITA 1.3-related features and fixes, see the DITA 1.3 label in the GitHub issues tracker.

## Related information

## [Accessibility in DITA-OT](https://www.oxygenxml.com/events/2017/dita-ot_day.html#Accessibility_DITA-OT)

Not only is accessible content often mandatory, it's also just a good idea -- assuming you want your content available to as many readers as possible. This session provides an overview of the accessibility features in output generated by the DITA-OT. While many features are automated thanks to the semantic nature of DITA elements, others rely on you to make sure your content includes everything it needs to. While going over these features, we will explain how DITA-OT handles your content, while also giving tips for how to ensure your content reaches users on all sorts of devices.

## [RNG to DTD and XSD using the DITA Open Toolkit](https://www.oxygenxml.com/events/2014/dita-ot_day.html#RNG_to_DTD_and_XSD_using_the_DITA_Open_Toolkit)

The new version of DITA, version 1.3, will use Relax NG as the normative grammar to express the DITA content models. George proposed this idea and provided a working prototype under the DITA-NG open source project and Eliot took this further making it an official proposal for DITA 1.3 and finalized its implementation. See how Relax NG simplifies the way DITA content models and specializations are defined and what other benefits it brings to DITA 1.3.

DITA 1.3 Part 3 latest errata version: All-Inclusive Edition (HTML) DITA 1.3 Part 3 latest errata version: All-Inclusive Edition (PDF) DITA 1.3 Part 3 latest errata version: Distribution ZIP of the DITA source OASIS DITA Technical Committee OASIS DITA Adoption Technical Committee

## DITA 2.0 preview support

DITA Open Toolkit 4.4 provides a preview of features for the upcoming OASIS DITA 2.0 specification. This preliminary processing support is provided on the basis of the latest drafts of the DITA 2.0 DTD and RELAX NG grammar files from OASIS (as of January 25, 2026).

DITA documents that reference the draft grammar files can be parsed, and where features overlap with DITA 1.3, those features will work as expected.

## DITA-OT 3.5 released April 27, 2020

DITA-OT 3.5 provided an initial preview of DITA 2.0 features.

- The new &lt;include&gt; element can be used to reference text or XML content from other files. In addition to the processing mandated by the specification, DITA-OT also supports the character set definition and line range extraction options previously provided for &lt;coderef&gt; elements (see Extended codeblock processing on page 99).
- The new @specializations attribute, which replaces the DITA 1.x @domains attribute, can now be used as an alternative method of declaring specialized attributes.
- The @outputclass attribute can now be specified as a flagging behavior in DITAVAL files. This allows you to flag an element with a CSS class keyword that will be added to the @class attribute value in the generated HTML. Output classes allow you to pick up predefined styles from existing web frameworks, and are more easily overridden with custom CSS files than the inline @style attributes generated by DITA 1.x flagging options such as @color and @backcolor.
- Titles can now be specified on simple tables, and &lt;simpletable&gt; entries now support row and column spanning attributes.
- Where DITA 1.x defined conflicting @class values for &lt;linktext&gt;, &lt;shortdesc&gt;, and &lt;searchtitle&gt; in maps and topics, the new draft of DITA 2.0 uses the topic-based @class value in all cases. Processing is updated to recognize the updated value when these elements are used in maps.

## DITA-OT 3.6 released December 19, 2020

DITA-OT 3.6 added support for additional DITA 2.0 features.

- Where earlier DITA versions relied on the &lt;object&gt; element to embed media in DITA source files, DITA 2.0 provides new &lt;audio&gt; and &lt;video&gt; elements that correspond to their HTML5 equivalents.
- For HTML5 compatibility, the new emphasis domain adds support for the &lt;strong&gt; and &lt;em&gt; elements in addition to the existing &lt;b&gt; and &lt;i&gt; elements in the highlighting domain.
- The troubleshooting domain has been updated with additional constructs that can be used to provide detailed diagnostic information.
- Several obsolete elements and attributes have been removed from DITA 2.0, including:
- &lt;boolean&gt;
- &lt;data-about&gt;
- &lt;indextermref&gt;
- @alt on &lt;image&gt;
- @navtitle on &lt;topicref&gt;
- @query on &lt;topicref&gt;
- @refcols on &lt;simpletable&gt;
- @xtrc
- @xtrf

## DITA-OT 3.7 released January 17, 2022

DITA-OT 3.7 added support for additional DITA 2.0 features.

- The new "combine" chunk action can be used to merge content into new output documents.

When the @chunk attribute is set to combine on a map, branch, or map reference, all source DITA documents grouped by that reference will be combined into a single document in the output.

(Support for the DITA 2.0 "split" chunk action has not yet been implemented.)

Note: The new chunk action is only applied if the root map has a DITA 2.0 doctype, such as:

```
<!DOCTYPE map PUBLIC "-//OASIS//DTD DITA 2.0 Map//EN" "map.dtd">
```

If the root map uses an unversioned (or 1.x) doctype, DITA 1.3 processing will be applied, and 2.0 chunk actions will be ignored. With a 2.0 root map, any 1.3 chunk actions are ignored.

- The new &lt;keytext&gt; element can be used to define variable text referenced by @keyref. Although the DITA 2.0 grammar files in this release support the use of &lt;keytext&gt; in authored files, DITA-OT 3.7 does not yet have processing support for the element.
- The new alternative titles domain and &lt;titlealt&gt; element (separate from the &lt;titlealts&gt; element in DITA 1.3) may be used when you need to use an alternate title, such as for a navigation title, search title, link title, subtitle, or title hint.
- The new @appid-role attribute is available on &lt;resourceid&gt;. The default is contextsensitive-help.
- The @keyref attribute was added to all elements in the highlighting domain and the new emphasis domain.
- The @href, @format, and @scope attributes are now used consistently for linking elements.
- Several obsolete elements and attributes have been removed from DITA 2.0, including:
- &lt;anchor&gt;
- &lt;anchorref&gt;
- &lt;data-about&gt;
- &lt;hasInstance&gt;
- &lt;hasKind&gt;
- &lt;hasNarrower&gt;
- &lt;hasPart&gt;
- &lt;hasRelated&gt;
- &lt;longquoteref&gt;
- &lt;relatedSubjects&gt;
- &lt;sectiondiv&gt;
- &lt;subjectRel&gt;
- &lt;subjectRelHeader&gt;
- &lt;subjectRelTable&gt;
- &lt;subjectRole&gt;
- @anchorref from &lt;map&gt;
- @copy-to
- @href, @format, @type, @scope, @reftitle from &lt;lq&gt; (@keyref remains)
- @locktitle
- @longdescref
- @mapkeyref
- @print
- @query
- @specentry from &lt;stentry&gt;

- @spectitle

## DITA-OT 4.0 released November 12, 2022

DITA-OT 4.0 added support for additional DITA 2.0 features.

- The new "split" chunk action can be used to break content into new output documents. #3942

When the @chunk attribute is set to split on a map, branch, or map reference, each topic from the referenced source document will be rendered as an individual document.

Note: The new chunk action is only applied if the root map has a DITA 2.0 doctype, such as:

```
<!DOCTYPE map PUBLIC "-//OASIS//DTD DITA 2.0 Map//EN" "map.dtd">
```

If the root map uses an unversioned (or 1.x) doctype, DITA 1.3 processing will be applied, and 2.0 chunk actions will be ignored. With a 2.0 root map, any 1.3 chunk actions are ignored.

## DITA-OT 4.1 released June 22, 2023

DITA-OT 4.1 added support for additional DITA 2.0 features.

- DITA 2.0 splits the programming and syntax domains (so you can use one without the other).

The syntax diagram elements move from the programming domain to a new syntax diagram domain, which results in new class attribute tokens. All elements and content models remain the same.

HTML5 and PDF processing has been updated for DITA-OT 4.1 to support syntax diagram elements from DITA 2.0, so that processing matches what those elements did in DITA 1.3. #4082

- DITA 2.0 removes the xNAL domain and classification domains. #4177

## DITA-OT 4.3 released February 15, 2025

DITA-OT 4.3 added support for additional DITA 2.0 features.

- HTML5 processing now supports the @height and @width attributes on the DITA 2.0 &lt;video&gt; element to ensure that videos are scaled correctly. #4570
- HTML5 and PDF processing has been updated to support the new DITA 2.0 emphasis domain elements: &lt;em&gt; for emphasis and &lt;strong&gt; for strong emphasis. #4571

## DITA-OT 4.4

DITA-OT 4.4 adds support for additional DITA 2.0 features.

- DITA-OT now supports the DITA 2.0 &lt;keytext&gt; element and implements the updated DITA 2.0 rules for generating key variable text. #4644

In DITA 2.0, the &lt;keytext&gt; element provides a more flexible way to define the text content for key references. When a key is defined with &lt;keytext&gt;, this content is used to populate key references that resolve to text.

Key processing now determines the DITA version of the map that declared each key and applies the appropriate resolution rules. When you combine DITA 1.x and DITA 2.0 maps in a single publication:

- Key references to keys defined in DITA 1.x maps use the &lt;keyword&gt; element for text resolution (as in previous versions).

- Key references to keys defined in DITA 2.0 maps use the &lt;keytext&gt; element for text resolution (following the DITA 2.0 specification).

This approach allows you to gradually migrate content to DITA 2.0 without rewriting existing key definitions. However, mixing DITA versions in a single publication is not generally recommended.

- Simple chunking cases in DITA 1.x maps can now be processed using the DITA 2.0 chunking module in compatibility mode. For example, a DITA 1.3 map with chunk="tocontent" is now processed as if it used the DITA 2.0 chunk="combine" action. This refactoring improves reliability by leveraging the newer chunking code, which has fewer bugs than the legacy implementation. Note that this may change how splitting operations generate file names. #4600
- The DITAVAL @outputclass attribute has been renamed to @add-outputclass to match the DITA 2.0 specification. Support for the old attribute name is retained for backwards compatibility, but a DOTA014W warning message is now generated when the deprecated @outputclass attribute is used. #4635
- DITA 2.0 chunk processing has been improved to support multiple operation tokens. This refactoring work lays the groundwork for future support of select tokens in DITA 2.0 chunk processing. #4711
- DITA-OT now supports the DITA 2.0 &lt;linktitle&gt; element and recognizes both the DITA 1.3 and DITA 2.0 class attributes for &lt;navtitle&gt;. When using a DITA 2.0 root map, the preprocessed map will contain both &lt;linktext&gt; (for DITA 1.3 compatibility) and &lt;linktitle&gt; (for DITA 2.0) elements. Plug-ins that handle &lt;navtitle&gt; or &lt;linktext&gt; may need to be updated to handle these new elements. #4734
- DITA 2.0 grammar files have been updated to the latest draft versions from OASIS (as of January 25, 2026). This update removes the &lt;state&gt; and &lt;unknown&gt; elements from the base grammar, changes the new @outputclass attribute in DITAVAL to @addoutputclass, and modifies how default values are set for @title-role in the Alternative Titles RNG module, for improved editing experience. #4744

In the technical content grammar, several elements have been removed from the Glossary Entry module:

- &lt;glossAbbreviation&gt;
- &lt;glossAlternateFor&gt;
- &lt;glossPartOfSpeech&gt;
- &lt;glossProperty&gt;
- &lt;glossScopeNote&gt;
- &lt;glossShortForm&gt;
- &lt;glossStatus&gt;

Note: Other new or revised features proposed for DITA 2.0 are not yet supported. Additional features will be implemented in future versions of DITA-OT as the specification evolves. Tip: For the latest status information on DITA 2.0-related features and fixes, see the DITA

2.0 label in the GitHub issues tracker.

## Related information

[OASIS DITA Technical Committee](https://www.oasis-open.org/committees/tc_home.php?wg_abbrev=dita)

## Implementation-dependent features

For certain features, the DITA specification allows conforming processors to choose between different implementation alternatives. In these cases, there may be differences in behavior when DITA content is handled by different processors. DITA-OT supports implementationspecific features by applying one or more of the permissible processing approaches.

## Chunking

DITA content can be divided or merged into new output documents in different ways, depending on the value of the @chunk attribute.

DITA-OT supports the following chunking methods:

- select-topic
- select-document
- select-branch
- by-topic
- by-document
- to-content
- to-navigation.

When no chunk attribute values are given, no chunking is performed.

Note: For HTML-based transformation types, this is effectively equivalent to selectdocument and by-document defaults.

Error recovery:

- When two tokens from the same category are used, no error or warning is thrown.
- When an unrecognized chunking method is used, no error or warning is thrown.

## Filtering

Error recovery:

- When there are multiple &lt;revprop&gt; elements with the same @val attribute, no error or warning is thrown
- When multiple prop elements define a duplicate attribute and value combination, attribute default, or fall-back behavior, the DOTJ007W warning is thrown.

## Debugging attributes

The debug attributes are populated as follows:

xtrf

xtrc

## Image scaling

If both height and width attributes are given, the image is scaled non-uniformly.

If the scale attribute is not an unsigned integer, no error or warning is thrown during preprocessing.

## Map processing

The XML trace filename is used to store the absolute system path of the original source document.

The XML trace counter stores an element counter with the following format:

```
element-name ":" integer-counter ";" line-number ":" column-number
```

When a &lt;topicref&gt; element that references a map contains child &lt;topicref&gt; elements, the DOTX068W error is thrown and the child &lt;topicref&gt; elements are ignored.

## Link processing

When the value of a hyperlink reference in the @href attribute is not a valid URI reference, the DOTJ054E error is thrown. Depending on the processing-mode setting, error recovery may be attempted.

## Copy-to processing

When the @copy-to attribute is specified on a &lt;topicref&gt;, the content of the &lt;shortdesc&gt; element is not used to override the short description of the topic.

## Coderef processing

When &lt;coderef&gt; elements are used within code blocks to reference external files with literal code samples, the system default character set is used as the target file encoding unless a different character set is explicitly defined via the mechanisms described under Character set definition on page 99.

## Extended codeblock processing

DITA-OT provides additional processing support beyond that which is mandated by the DITA specification. These extensions can be used to define character encodings or line ranges for code references, normalize indentation, add line numbers or display whitespace characters in code blocks.

## Character set definition

For &lt;coderef&gt; elements, DITA-OT supports defining the code reference target file encoding using the @format attribute. The supported format is:

```
format (";" space* "charset=" charset)?
```

If a character set is not defined, the system default character set will be used. If the character set is not recognized or supported, the DOTJ052E error is thrown and the system default character set is used as a fallback.

```
<coderef href="unicode.txt" format="txt; charset=UTF-8"/>
```

As of DITA-OT 3.3, the default character set for code references can be changed by adding the default.coderef-charset key to the configuration.properties file:

```
default.coderef-charset = ISO-8859-1
```

The character set values are those supported by the Java Charset class.

Note: As of DITA-OT 4.0, the default character set for code references has been changed from the system default encoding to UTF-8.

## Line range extraction

Code references can be limited to extract only a specified line range by defining the linerange pointer in the URI fragment. The format is:

```
uri ("#line-range(" start ("," end)? ")" )?
```

Start and end line numbers start from 1 and are inclusive. If the end range is omitted, the range ends on the last line of the file.

```
<coderef href="Parser.scala#line-range(5,10)" format="scala"/>
```

Only lines from 5 to 10 will be included in the output.

## RFC 5147

DITA-OT also supports the line position and range syntax from RFC 5147. The format for line range is:

```
uri ("#line=" start? "," end? )?
```

Start and end line numbers start from 0 and are inclusive and exclusive, respectively. If the start range is omitted, the range starts from the first line; if the end range is omitted, the range ends on the last line of the file. The format for line position is:

```
uri ("#line=" position )?
```

The position line number starts from 0.

```
<coderef href="Parser.scala#line=4,10" format="scala"/>
```

Only lines from 5 to 10 will be included in the output.

## Line range by content

Instead of specifying line numbers, you can also select lines to include in the code reference by specifying keywords (or "tokens") that appear in the referenced file.

DITA-OT supports the token pointer in the URI fragment to extract a line range based on the file content. The format for referencing a range of lines by content is:

```
uri ("#token=" start? ("," end)? )?
```

Lines identified using start and end tokens are exclusive: the lines that contain the start token and end token will be not be included. If the start token is omitted, the range starts from the first line in the file; if the end token is omitted, the range ends on the last line of the file.

Given a Haskell source file named fact.hs with the following content,

```
1 --·START-FACT 2 fact·::·Int·->·Int 3 fact·0·=·1 5 --·END-FACT
```

```
4 fact·n·=·n·*·fact·(n-1) 6 main·=·print·$·fact·7
```

a range of lines can be referenced as:

```
<coderef href="fact.hs#token=START-FACT,END-FACT"/>
```

to include the range of lines that follows the START-FACT token on Line 1, up to (but not including) the line that contains the END-FACT token (Line 5). The resulting &lt;codeblock&gt; would contain lines 2-4:

```
fact :: Int -> Int
```

```
fact 0 = 1 fact n = n * fact (n-1)
```

Tip: This approach can be used to reference code samples that are frequently edited. In these cases, referencing line ranges by line number can be error-prone, as the target line range for the reference may shift if preceding lines are added or removed. Specifying ranges by line content makes references more robust, as long as the token keywords are preserved when the referenced resource is modified.

## Whitespace normalization

DITA-OT can adjust the leading whitespace in code blocks to remove excess indentation and keep lines short. Given an XML snippet in a codeblock with lines that all begin with spaces (indicated here as dots "·"),

```
··<subjectdef keys="audience"> ····<subjectdef keys="novice"/> ····<subjectdef keys="expert"/> ··</subjectdef>
```

DITA-OT can remove the leading whitespace that is common to all lines in the code block. To trim the excess space, set the @outputclass attribute on the &lt;codeblock&gt; element to include the normalize-space keyword.

In this case, two spaces ("··") would be removed from the beginning of each line, shifting content to the left by two characters, while preserving the indentation of lines that contain additional whitespace (beyond the common indent):

```
<subjectdef keys="audience"> ··<subjectdef keys="novice"/> ··<subjectdef keys="expert"/> </subjectdef>
```

## Whitespace visualization (PDF)

DITA-OT can be set to display the whitespace characters in code blocks to visualize indentation in PDF output.

To enable this feature, set the @outputclass attribute on the &lt;codeblock&gt; element to include the show-whitespace keyword.

When PDF output is generated, space characters in the code will be replaced with a middle dot or "interpunct" character ( · ); tab characters are replaced with a rightwards arrow and three spaces ( → ).

```
→ for·i·in·0..10·{ → → println(i) → }
```

Figure 14: Sample Java code with visible whitespace characters (PDF only)

## Line numbering (PDF)

DITA-OT can be set to add line numbers to code blocks to make it easier to distinguish specific lines.

To enable this feature, set the @outputclass attribute on the &lt;codeblock&gt; element to include the show-line-numbers keyword.

```
1 → for·i·in·0..10·{
```

```
2 → → println(i) 3 → }
```

Figure 15: Sample Java code with line numbers and visible whitespace characters (PDF only)

## Related concepts

Resolve topic fragments and code references (topic-fragment) on page 80

The topic-fragment step expands content references to elements in the same topic and resolves references made with the &lt;coderef&gt; element. This step is implemented in SAX pipes.

## DITA features in the documentation

DITA Open Toolkit uses various recent DITA features in the project documentation.

The source files for the DITA-OT documentation include examples of the following DITA features (among others):

- subjectScheme classification for controlling available attributes
- profiling and branch filtering (novice/expert content)
- extending topics with conref push
- keys and key references
- XML mention domain

## Subject schemes

Various topics, sections and elements in the docs are profiled by audience:

```
1 <li·id="novice-variables-last"·audience="novice"> 2 ··<p·id="common-format-info"> 3 ····<varname>format</ varname>·is·the·output·format·(transformation·type).·This·argument·corresponds·to·the 4 ····common·parameter·<xref·keyref="parameters-base/transtype"/ >.·Use·the·same·values·as·for·the 5 ······<parmname>transtype</ parmname>·build·parameter,·for·example·<option>html5</option>·or 6 ······<option>pdf</option>.</p> 7 </li>
```

An "audience" subject scheme controls the values that are available for the @audience attribute:

```
1 <subjectdef·keys="audience"> 2 ··<subjectdef·keys="novice"/> 3 ··<subjectdef·keys="expert"/> 4 ··<subjectdef·keys="xslt-customizer"/> 5 </subjectdef>
```

A dedicated subject scheme map defines several series of permissible values for @outputclass attributes, which apply styling to elements on the project website, enable extended codeblock processing such as whitespace visualization and line numbering in PDF output, or trigger HTML5-compliant syntax highlighting via Prism.

```
1 <schemeref·href="subjectscheme-outputclass.ditamap"/>
```

Branch filtering: re-using profiled content

Installing DITA-OT pulls a subset of the build description from using the dita command, filtered to display only content deemed suitable for novice users under :

```
1 <topicref·href="using-dita-command.dita" 2 ··········keys="first-build-using-dita-command"·locktitle="yes"> 3 ··<topicmeta> 4 ····<navtitle>First·build</navtitle> 5 ··</topicmeta> 6 ··<ditavalref·href="../resources/novice.ditaval"> 7 ····<ditavalmeta> 8 ······<dvrResourcePrefix>first-build-</dvrResourcePrefix> 9 ····</ditavalmeta> 10 ··</ditavalref> 11 </topicref>
```

The same content appears later in with additional information on arguments, options and examples.

```
1 <topicref·href="using-dita-command.dita" 2 ··········keys="build-using-dita-command"·locktitle="yes"> 3 ··<topicmeta> 4 ····<navtitle>Using·the·<cmdname>dita</cmdname>·command</navtitle> 5 ··</topicmeta> 6 ··<ditavalref·href="../resources/expert.ditaval"> 7 ····<ditavalmeta> 8 ······<dvrResourcePrefix>build-</dvrResourcePrefix> 9 ····</ditavalmeta> 10 ··</ditavalref>
```

## Conref push

The docs build uses the conref push mechanism (with the pushreplace, mark, and pushafter conactions) to extend the parameter descriptions embedded in the default plugins:

```
1 <plentry·id="args.csspath"> 2 ··<pt> 3 ····<parmname>args.csspath</parmname> 4 ··</pt> 5 ··<pd·conaction="pushreplace"·conref="parameters-html5.dita#html5/ args.csspath.desc"> 6 ····<div·conref="./ant-parameters-details.dita#base-html/ args.csspath.desc"/> 7 ··</pd> 8 ··<pd·conaction="mark"·conref="parameters-html5.dita#html5/ args.csspath.desc"/> 9 ··<pd·conaction="pushafter"> 10 ····<div·conref="./ant-parameters-details.dita#base-html/ args.csspath.details"/> 11 ··</pd> 12 </plentry>
```

The pushed content appears in the output after the default description. (See HTML-based output parameters on page 26.)

Tip: You could also use the same mechanism to extend the documentation with custom information that applies only to your company's toolkit distribution.

## Keys and key references

The key-definitions.ditamap defines keys for version references, re-usable links, etc.

This key definition defines the maintenance release version:

```
<keydef keys="maintenance-version">
```

```
<topicmeta> <keywords> <keyword>4.4.2</keyword> </keywords> </topicmeta> </keydef>
```

In topics, the keyword is used in place of hard-coded version references:

&lt;title&gt;DITA Open Toolkit &lt;keyword keyref="maintenance-version"/&gt; Release Notes&lt;/title&gt;

## XML mention domain

The docs use the XML mention domain to mark up XML elements and attributes:

```
<li id="1777"> DITA 1.3: Initial support has been added for the <xmlatt>orient</xmlatt> attribute on <xmlelement>table</xmlelement> elements. These changes allow Antenna House Formatter to render tables in landscape mode when the <xmlatt>orient</xmlatt> attribute is set to <option>land</option>. […]
```

```
</li>
```

When the toolkit generates output for the sample above:

- the XML element name is wrapped in angle brackets as &lt;table&gt;
- the attribute name is prefixed with an "at" sign as @orient

<!-- image -->

## Extension point reference

## Topics:

- All DITA-OT extension points
- General extension points
- Pre-processing extension points
- XSLT-import extension points
- XSLT-parameter extension points
- Version and support information
- Extension points by plug-in

DITA Open Toolkit provides a series of extension points that can be used to integrate changes into the core code. Extension points are defined in the plugin.xml file for each plug-in. When plug-ins are installed, DITA-OT makes each extension visible to the rest of the toolkit.

Depending on which extension points you use, your custom code will either run whenever output is generated, before or after certain processing stages, or only with certain transformation types.

## Extension points govern when code runs

- To run a custom Ant target after the pre-processing stage regardless of transformation type, use depend.preprocess.post
- To run an Ant target before the copy-html step when generating HTML output, use depend.preprocess.copyhtml.pre

## Checking the transformation type

If you want to isolate your custom code so it only runs when output is generated for a particular transformation type, you can define a condition that checks the transtype before running the custom code.

```
1 <!--·Add·a·condition·that·checks·the·transtype·-- > 2 <condition·property="isYourTranstype"> 3 ··<matches·pattern="your.transtype"·string="${transtype}"/ > 4 </condition>
```

You can then check this condition before running your custom code:

```
1 <!--·Check·the·condition·before·running·your·target·-- > 2 <target·name="yourtarget"·if="${isYourTranstype}"> 3 ··⋮ 4 </target>
```

## Related information

Extending the DITA Open Toolkit: How crazy can you get?

DITA-OT includes extension points that let you do any number of things. This session will cover what's available, what you should or shouldn't extend, and give out sample plugins to slice and dice your content.

## All DITA-OT extension points

The pre-defined extension points can be used to add new functionality to DITA-OT. If your toolkit installation includes custom plug-ins that define additional extension points, you can add to this list by rebuilding the DITA-OT documentation.

## dita.conductor.target

## dita.conductor.target.relative

## dita.conductor.plugin

Defined in plug-in org.dita.base. Adds an Ant import to the main Ant build file.

<!-- image -->

Attention: This extension point is deprecated; use ant.import instead.

Defined in plug-in org.dita.base. Adds an Ant import to the main Ant build file. Tip: As of DITA-OT 3.0, the ant.import extension point can be used instead.

Defined in plug-in org.dita.base.

## ant.import

Ant conductor plug-in information

Defined in plug-in org.dita.base.

## depend.preprocess.chunk.pre

Adds an Ant import to the main Ant build

file.

Defined in plug-in org.dita.base.

## depend.preprocess.clean-temp.pre

Runs an Ant target before the chunk step in

the pre-processing stage.

Defined in plug-in org.dita.base.

## depend.preprocess.coderef.pre

Runs an Ant target before the clean-temp

step in the pre-processing stage.

Defined in plug-in org.dita.base.

## org.dita.pdf2.catalog.relative

Runs an Ant target before the coderef step

in the pre-processing stage.

Defined in plug-in org.dita.pdf2.

## dita.xsl.conref

Adds the content of a catalog file to the main

catalog file for the PDF plug-in.

Defined in plug-in org.dita.base.

## dita.preprocess.conref.param

Content reference XSLT import

Defined in plug-in org.dita.base.

## depend.preprocess.conref.pre

Content reference XSLT parameters

Defined in plug-in org.dita.base.

## depend.preprocess.conrefpush.pre

Runs an Ant target before the conref step in

the pre-processing stage.

Defined in plug-in org.dita.base.

## depend.preprocess.copy-html.pre

Runs an Ant target before the conrefpush

step in the pre-processing stage.

Defined in plug-in org.dita.base.

Runs an Ant target before the copy-html step in the pre-processing stage. depend.preprocess.copy-files.pre Defined in plug-in org.dita.base. Runs an Ant target before the copy-files step in the pre-processing stage. depend.preprocess.copy-flag.pre Defined in plug-in org.dita.base. Runs an Ant target before the copy-flag step in the pre-processing stage. depend.preprocess.copy-image.pre Defined in plug-in org.dita.base. Runs an Ant target before the copy-image step in the pre-processing stage. depend.preprocess.copy-subsidiary.pre Defined in plug-in org.dita.base. Runs an Ant target before the copysubsidiary step in the pre-processing stage. dita.parser Defined in plug-in org.dita.base. Custom DITA parser depend.preprocess.debug-filter.pre Defined in plug-in org.dita.base. Runs an Ant target before the debug-filter step in the pre-processing stage. dita.preprocess.debug-filter.param Defined in plug-in org.dita.base. Debug filter module parameters dita.preprocess.map-reader.param Defined in plug-in org.dita.base. Debug filter module parameters dita.preprocess.topic-reader.param Defined in plug-in org.dita.base. Debug filter module parameters dita.xsl.messages Defined in plug-in org.dita.base. Adds new diagnostic messages to DITA-OT. dita.conductor.eclipse.toc.param Defined in plug-in org.dita.eclipsehelp. Pass parameters to the XSLT step that generates the Eclipse Help table of contents (TOC). dita.xsl.eclipse.toc Defined in plug-in org.dita.eclipsehelp. Overrides the default XSLT step that generates the Eclipse Help table of contents (TOC). dita.map.eclipse.index.pre Defined in plug-in org.dita.eclipsehelp. Runs an Ant target before the Eclipse index extraction process. dita.xsl.eclipse.plugin Defined in plug-in org.dita.eclipsehelp. Overrides the default XSLT step that generates the plugin.xml file for Eclipse Help. dita.basedir-resource-directory Defined in plug-in org.dita.base. Flag to use basedir as resource directory dita.conductor.pdf2.formatter.check Defined in plug-in org.dita.pdf2. Formatter check depend.org.dita.pdf2.format.post Defined in plug-in org.dita.pdf2. Formatting post-target depend.org.dita.pdf2.format.pre Defined in plug-in org.dita.pdf2. Formatting pre-target depend.org.dita.pdf2.format Defined in plug-in org.dita.pdf2. Formatting target depend.preprocess.gen-list.pre Defined in plug-in org.dita.base. Runs an Ant target before the gen-list step in the pre-processing stage. dita.xsl.strings Defined in plug-in org.dita.base. Generated text dita.xsl.htmlhelp.map2hhc Defined in plug-in org.dita.htmlhelp. Overrides the default XSLT step that generates the HTML Help contents (.hhc) file. dita.xsl.htmlhelp.map2hhp Defined in plug-in org.dita.htmlhelp. Overrides the default XSLT step that generates the HTML Help project (.hhp) file. dita.conductor.html.param Defined in plug-in org.dita.xhtml. Pass parameters to the HTML and HTML Help transformations. dita.html.extensions Defined in plug-in org.dita.base. HTML file extension dita.xsl.html.cover Defined in plug-in org.dita.xhtml. Overrides the default HTML cover page generation process. dita.xsl.htmltoc Defined in plug-in org.dita.xhtml. Overrides the default XSLT step that generates the HTML table of contents (TOC). dita.xsl.xhtml Defined in plug-in org.dita.xhtml. Overrides the default HTML or XHTML transformation, including HTML Help and Eclipse Help. The referenced file is integrated directly into the XSLT step that generates XHTML. dita.conductor.xhtml.toc.param Defined in plug-in org.dita.xhtml. Pass parameters to the XSLT step that generates the XHTML table of contents (TOC). dita.conductor.html5.toc.param Defined in plug-in org.dita.html5. Pass parameters to the XSLT step that generates the HTML5 table of contents (TOC).

dita.xsl.html5.cover Defined in plug-in org.dita.html5. Overrides the default HTML5 cover page generation process. dita.xsl.html5.toc Defined in plug-in org.dita.html5. Overrides the default XSLT step that generates the HTML5 table of contents (TOC). dita.xsl.html5 Defined in plug-in org.dita.html5. Overrides the default HTML5 transformation. The referenced file is integrated directly into the XSLT step that generates HTML5. dita.conductor.html5.param Defined in plug-in org.dita.html5. Pass parameters to the HTML5 transformation. dita.image.extensions Defined in plug-in org.dita.base. Image file extension depend.org.dita.pdf2.index Defined in plug-in org.dita.pdf2. Indexing target init.template Defined in plug-in org.dita.base. Init subcommand template depend.org.dita.pdf2.init.pre Defined in plug-in org.dita.pdf2. Initialization pre-target dita.conductor.lib.import Defined in plug-in org.dita.base. Adds a Java library to the DITA-OT classpath. depend.preprocess.keyref.pre Defined in plug-in org.dita.base. Runs an Ant target before the keyref step in the pre-processing stage. dita.xsl.maplink Defined in plug-in org.dita.base. Map link XSLT import depend.preprocess.maplink.pre Defined in plug-in org.dita.base. Runs an Ant target before the maplink step in the pre-processing stage. dita.preprocess.mappull.param Defined in plug-in org.dita.base. Map pull XSLT parameters dita.xsl.mappull Defined in plug-in org.dita.base. Map pull XSLT import depend.preprocess.mappull.pre Defined in plug-in org.dita.base. Runs an Ant target before the mappull step in the pre-processing stage. dita.xsl.mapref Defined in plug-in org.dita.base. Map reference XSLT import dita.preprocess.mapref.param Defined in plug-in org.dita.base.

Map reference XSLT parameters depend.preprocess.mapref.pre Defined in plug-in org.dita.base. Runs an Ant target before the mapref step in the pre-processing stage. dita.xsl.markdown Defined in plug-in org.lwdita. Markdown overrides XSLT import depend.preprocess.move-metaentries.pre Defined in plug-in org.dita.base. Runs an Ant target before the move-metaentries step in the pre-processing stage. dita.xsl.xslfo.i18n-postprocess Defined in plug-in org.dita.pdf2. PDF I18N postprocess import dita.xsl.xslfo Defined in plug-in org.dita.pdf2. Overrides the default PDF transformation. The referenced XSL file is integrated directly into the XSLT step that generates the XSLFO. dita.conductor.pdf2.param Defined in plug-in org.dita.pdf2. Pass parameters to the PDF transformation. org.dita.pdf2.xsl.topicmerge Defined in plug-in org.dita.pdf2. PDF2 topic merge XSLT import dita.catalog.plugin-info Defined in plug-in org.dita.base. Plug-in XML catalog information package.support.email Defined in plug-in org.dita.base. Specifies the e-mail address of the person who provides support for the DITA-OT plugin. package.support.name Defined in plug-in org.dita.base. Specifies the person who provides support for the DITA-OT plug-in. package.version Defined in plug-in org.dita.base. Specifies the version of the DITA-OT plug-in. depend.preprocess.post Defined in plug-in org.dita.base. Runs an Ant target after the pre-processing stage. depend.preprocess.pre Defined in plug-in org.dita.base. Runs an Ant target before the pre-processing stage. dita.transtype.print Defined in plug-in org.dita.base. Defines a transformation as a print type. dita.resource.extensions Defined in plug-in org.dita.base. Resource file extension depend.preprocess2.maps.post Defined in plug-in org.dita.base. Runs an Ant target after pre-processing maps

## depend.preprocess2.topics.post

Defined in plug-in org.dita.base.

## depend.preprocess2.maps.pre

Runs an Ant target after pre-processing

topics

Defined in plug-in org.dita.base.

## depend.preprocess2.topics.pre

Runs an Ant target before pre-processing

maps

Defined in plug-in org.dita.base.

## dita.xsl.topicpull

Runs an Ant target before pre-processing

topics

Defined in plug-in org.dita.base.

## dita.preprocess.topicpull.param

Topic pull XSLT import

Defined in plug-in org.dita.base.

## depend.preprocess.topicpull.pre

Topic pull XSLT parameters

Defined in plug-in org.dita.base.

## dita.conductor.transtype.check

Runs an Ant target before the topicpull

step in the pre-processing stage.

Defined in plug-in org.dita.base.

## depend.validate

Adds a new value to the list of valid

transformation types.

Tip: This extension point is still supported for backwards compatibility, but since DITAOT 2.1, any new customizations should instead use the &lt;transtype&gt; element in the Plug-in descriptor file to define a new transformation.

Defined in plug-in org.dita.validate.

## dita.conductor.xhtml.param

Defines an Ant target to run with the dita validate subcommand after pre-processing.

Defined in plug-in org.dita.xhtml.

## dita.specialization.catalog

Pass parameters to the XHTML and Eclipse

Help transformations.

Defined in plug-in org.dita.base.

## dita.specialization.catalog.relative

Adds the content of a catalog file to the main

DITA-OT catalog file.

<!-- image -->

Attention: This extension point is deprecated; use dita.specialization.catalog.relative instead.

Defined in plug-in org.dita.base. Adds the content of a catalog file to the main DITA-OT catalog file.

## General extension points

These extension points enable you to extend DITA-OT. You can add Ant targets or imports; add a Java library to the classpath parameter; add a new transformation type; extend a catalog file; add new diagnostic messages, and more.

## ant.import

dita.conductor.lib.import Adds an Ant import to the main Ant build file.

Adds a Java library to the DITA-OT classpath.

dita.conductor.target

dita.conductor.target.relative

dita.conductor.transtype.check

## dita.specialization.catalog

## dita.specialization.catalog.relative

dita.transtype.print dita.xsl.messages

org.dita.pdf2.catalog.relative

## Related reference

Extension points in org.dita.base on page 119

Adds an Ant import to the main Ant build file.

<!-- image -->

Attention: This extension point is deprecated; use ant.import instead.

Adds an Ant import to the main Ant build file.

Tip: As of DITA-OT 3.0, the ant.import extension point can be used instead.

Adds a new value to the list of valid transformation types.

Tip: This extension point is still supported for backwards compatibility, but since DITAOT 2.1, any new customizations should instead use the &lt;transtype&gt; element in the Plug-in descriptor file to define a new transformation.

Adds the content of a catalog file to the main DITA-OT catalog file.

<!-- image -->

Attention: This extension point is deprecated; use dita.specialization.catalog.relative instead.

Adds the content of a catalog file to the main DITA-OT catalog file.

Defines a transformation as a print type.

Adds new diagnostic messages to DITA-OT.

Adds the content of a catalog file to the main catalog file for the PDF plug-in.

The org.dita.base plug-in provides common extension points that are available to extend processing in all transformations that DITA Open Toolkit supports.

## Pre-processing extension points

You can use these extension points to run an Ant target before or after the pre-processing stage. If necessary, you can also run an Ant target before a specific pre-processing step - but this approach is not recommended.

Tip: For maximum compatibility with future versions of DITA-OT, most plug-ins should use the extension points that run before or after pre-processing.

| depend.preprocess.pre   | Runs an Ant target before the pre-processing stage.   |
|-------------------------|-------------------------------------------------------|
| depend.preprocess.post  | Runs an Ant target after the pre-processing stage.    |

## Legacy pre-processing extensions

The following extension points are available in the original preprocess pipeline that was used by default for all transformations prior to DITA-OT 3.0. These extensions are not available in the newer map-first pre-processing pipeline (preprocess2), which is used in the PDF and HTML Help transformations as of DITA-OT 3.0.

<!-- image -->

CAUTION: The internal order of pre-processing steps is subject to change between versions of DITA-OT. New versions may remove, reorder, combine, or add steps to the process, so the extension points within the pre-processing stage should only be used if absolutely necessary.

| depend.preprocess.chunk.pre           | Runs an Ant target before the chunk step in the pre-processing stage.            |
|---------------------------------------|----------------------------------------------------------------------------------|
| depend.preprocess.coderef.pre         | Runs an Ant target before the coderef step in the pre-processing stage.          |
| depend.preprocess.conref.pre          | Runs an Ant target before the conref step in the pre-processing stage.           |
| depend.preprocess.conrefpush.pre      | Runs an Ant target before the conrefpush step in the pre-processing stage.       |
| depend.preprocess.clean-temp.pre      | Runs an Ant target before the clean-temp step in the pre-processing stage.       |
| depend.preprocess.copy-files.pre      | Runs an Ant target before the copy-files step in the pre-processing stage.       |
| depend.preprocess.copy-flag.pre       | Runs an Ant target before the copy-flag step in the pre-processing stage.        |
| depend.preprocess.copy-html.pre       | Runs an Ant target before the copy-html step in the pre-processing stage.        |
| depend.preprocess.copy-image.pre      | Runs an Ant target before the copy-image step in the pre-processing stage.       |
| depend.preprocess.copy-subsidiary.pre | Runs an Ant target before the copy- subsidiary step in the pre-processing stage. |
| depend.preprocess.debug-filter.pre    | Runs an Ant target before the debug-filter step in the pre-processing stage.     |

| depend.preprocess.gen-list.pre           | Runs an Ant target before the gen-list step in the pre-processing stage.           |
|------------------------------------------|------------------------------------------------------------------------------------|
| depend.preprocess.keyref.pre             | Runs an Ant target before the keyref step in the pre-processing stage.             |
| depend.preprocess.maplink.pre            | Runs an Ant target before the maplink step in the pre-processing stage.            |
| depend.preprocess.mappull.pre            | Runs an Ant target before the mappull step in the pre-processing stage.            |
| depend.preprocess.mapref.pre             | Runs an Ant target before the mapref step in the pre-processing stage.             |
| depend.preprocess.move-meta- entries.pre | Runs an Ant target before the move-meta- entries step in the pre-processing stage. |
| depend.preprocess.topicpull.pre          | Runs an Ant target before the topicpull step in the pre-processing stage.          |

## Related reference

Extension points in org.dita.base on page 119 The org.dita.base plug-in provides common extension points that are available to extend processing in all transformations that DITA Open Toolkit supports.

## XSLT-import extension points

You can use these extension points to override XSLT processing steps in pre-processing and certain transformation types. The value of the @file attribute in the &lt;feature&gt; element specifies a relative path to an XSL file in the current plug-in. The plug-in installer adds a XSL import statement to the default DITA-OT code, so that the XSL override becomes part of the normal build.

## Pre-processing

| You can use the following extension points to add XSLT processing to modules in the pre- processing pipeline:   | You can use the following extension points to add XSLT processing to modules in the pre- processing pipeline:                                           |
|-----------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| dita.xsl.conref                                                                                                 | Overrides the pre-processing step that resolves conref.                                                                                                 |
| dita.xsl.maplink                                                                                                | Overrides the maplink step in the pre- processing pipeline. This is the step that generates map-based links.                                            |
| dita.xsl.mappull                                                                                                | Overrides the mappull step in the pre- processing pipeline. This is the step that updates navigation titles in maps and causes attributes to cascade.   |
| dita.xsl.mapref                                                                                                 | Overrides the mapref step in the pre- processing pipeline. This is the step that resolves references to other maps.                                     |
| dita.xsl.topicpull                                                                                              | Overrides the topicpull step in the pre- processing pipeline. This is the step that pulls text into <xref> elements, as well as performing other tasks. |

## Transformations

You can use the following extension points to add XSLT processing to modules in DITA-OT transformations:

| dita.map.eclipse.index.pre   | Runs an Ant target before the Eclipse index extraction process.                                                                                                               |
|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| dita.xsl.eclipse.plugin      | Overrides the default XSLT step that generates the plugin.xml file for Eclipse Help.                                                                                          |
| dita.xsl.eclipse.toc         | Overrides the default XSLT step that generates the Eclipse Help table of contents (TOC).                                                                                      |
| dita.xsl.html.cover          | Overrides the default HTML cover page generation process.                                                                                                                     |
| dita.xsl.htmltoc             | Overrides the default XSLT step that generates the HTML table of contents (TOC).                                                                                              |
| dita.xsl.html5               | Overrides the default HTML5 transformation. The referenced file is integrated directly into the XSLT step that generates HTML5.                                               |
| dita.xsl.html5.cover         | Overrides the default HTML5 cover page generation process.                                                                                                                    |
| dita.xsl.html5.toc           | Overrides the default XSLT step that generates the HTML5 table of contents (TOC).                                                                                             |
| dita.xsl.htmlhelp.map2hhc    | Overrides the default XSLT step that generates the HTML Help contents (.hhc) file.                                                                                            |
| dita.xsl.htmlhelp.map2hhp    | Overrides the default XSLT step that generates the HTML Help project (.hhp) file.                                                                                             |
| dita.xsl.xhtml               | Overrides the default HTML or XHTML transformation, including HTML Help and Eclipse Help. The referenced file is integrated directly into the XSLT step that generates XHTML. |
| dita.xsl.xslfo               | Overrides the default PDF transformation. The referenced XSL file is integrated directly into the XSLT step that generates the XSL- FO.                                       |

## Example

The following two files represent a complete (albeit simple) plug-in that adds a company banner to the XHTML output. The plugin.xml file declares an XSLT file that extends the XHTML processing; the xsl/header.xsl file overrides the default header processing to provide a company banner.

1 &lt;?xml·version="1.0"·encoding="UTF-8"?&gt;

2 &lt;plugin·id="com.example.brandheader"&gt;

- 3 ··&lt;feature·extension="dita.xsl.xhtml"·file="xsl/header.xsl"/&gt;

```
4 </plugin>
```

## Figure 16: Contents of the plugin.xml file

```
1 <?xml·version="1.0"·encoding="UTF-8"?> 2 <xsl:stylesheet·version="1.0"·xmlns:xsl="http://www.w3.org/1999/XSL/ Transform"> 3 ··<xsl:template·name="gen-user-header"> 4 ····<div> 5 ······<img·src="http://www.example.com/company_banner.jpg"· 6 ···········alt="Example·Company·Banner"/> 7 ····</div> 8 ··</xsl:template> 9 </xsl:stylesheet>
```

Figure 17: Contents of the xsl/header.xsl file

## XSLT-parameter extension points

You can use these extension points to pass parameters into existing XSLT steps in both the pre-processing pipeline and DITA-OT transformation. The parameters generally will be available as global &lt;xsl:param&gt; values with XSLT overrides.

## Pre-processing

You can use the following extension points to pass parameters to modules in the preprocessing pipeline:

| dita.preprocess.conref.param    | Pass parameters to the conref module in the pre-processing pipeline    |
|---------------------------------|------------------------------------------------------------------------|
| dita.preprocess.mappull.param   | Pass parameters to the mappull module in the pre-processing pipeline   |
| dita.preprocess.mapref.param    | Pass parameters to the mapref module in the pre-processing pipeline    |
| dita.preprocess.topicpull.param | Pass parameters to the topicpull module in the pre-processing pipeline |

## Transformations

You can use the following extension points to pass parameters to modules in DITA-OT transformations:

| dita.conductor.eclipse.toc.param   | Pass parameters to the XSLT step that generates the Eclipse Help table of contents (TOC).   |
|------------------------------------|---------------------------------------------------------------------------------------------|
| dita.conductor.html.param          | Pass parameters to the HTML and HTML Help transformations.                                  |
| dita.conductor.html5.param         | Pass parameters to the HTML5 transformation.                                                |
| dita.conductor.html5.toc.param     | Pass parameters to the XSLT step that generates the HTML5 table of contents (TOC).          |
| dita.conductor.pdf2.param          | Pass parameters to the PDF transformation.                                                  |

| dita.conductor.xhtml.param     | Pass parameters to the XHTML and Eclipse Help transformations.                     |
|--------------------------------|------------------------------------------------------------------------------------|
| dita.conductor.xhtml.toc.param | Pass parameters to the XSLT step that generates the XHTML table of contents (TOC). |

## Example

The following two files represent a complete (albeit simple) plug-in that passes the parameters defined in the insertParameters.xml file to the XHTML transformation process.

```
1 <plugin·id="com.example.newparam"> 3 ···········file="insertParameters.xml"/>
```

```
2 ··<feature·extension="dita.conductor.xhtml.param" 4 </plugin>
```

## Figure 18: Contents of the plugin.xml file

```
1 <dummy·xmlns:if="ant:if"·xmlns:unless="ant:unless"> 2 ··<!--·Any·Ant·code·allowed·in·xslt·task·is·possible.·Example:·--> 3 ··<param·name="paramNameinXSLT"·expression="${antProperty}" 4 ·········if:set="antProperty"/> 5 </dummy>
```

Figure 19: Contents of the insertParameters.xml

## Version and support information

You can use these extension points to define version and support information for a plugin. Currently, DITA-OT does not do anything with this information, but it might do so in the future.

| package.support.name   | Specifies the person who provides support for the DITA-OT plug-in.                        |
|------------------------|-------------------------------------------------------------------------------------------|
| package.support.email  | Specifies the e-mail address of the person who provides support for the DITA-OT plug- in. |
| package.version        | Specifies the version of the DITA-OT plug-in.                                             |
|                        | The value uses the following syntax:                                                      |

```
major.minor.micro.qualifier
```

## where:

- major is a number and is required.
- minor is a number and is optional.
- micro is a number and is optional.
- qualifier is optional and can be composed of numerals, uppercase or lower case letters, underscores, and hyphens.

By default, the package.version value is set to 0.0.0.

## Example

```
1 <plugin·id="com.example.WithSupportInfo"> 2 ··<feature·extension="package.support.name"·value="Joe·the·Author"/> 3 ··<feature·extension="package.support.email"·value="joe@example.com"/> 4 ··<feature·extension="package.version"·value="1.2.3"/> 5 </plugin>
```

## Related reference

Extension points in org.dita.base on page 119

The org.dita.base plug-in provides common extension points that are available to extend processing in all transformations that DITA Open Toolkit supports.

## Extension points by plug-in

The default plug-ins that ship with DITA Open Toolkit include a series of extension points that can be used to modify various aspects of toolkit processing.

If your toolkit installation includes custom plug-ins that define additional extension points, you can add topics by rebuilding the DITA-OT documentation.

## Related tasks

Rebuilding the DITA-OT documentation

## Extension points in org.dita.base

The org.dita.base plug-in provides common extension points that are available to extend processing in all transformations that DITA Open Toolkit supports.

## ant.import

## depend.preprocess.chunk.pre

## depend.preprocess.clean-temp.pre

## depend.preprocess.coderef.pre

## depend.preprocess.conref.pre

## depend.preprocess.conrefpush.pre

## depend.preprocess.copy-files.pre

## depend.preprocess.copy-flag.pre

## depend.preprocess.copy-html.pre

## depend.preprocess.copy-image.pre

Adds an Ant import to the main Ant build file.

Runs an Ant target before the chunk step in the pre-processing stage.

Runs an Ant target before the clean-temp step in the pre-processing stage.

Runs an Ant target before the coderef step in the pre-processing stage.

Runs an Ant target before the conref step in the pre-processing stage.

Runs an Ant target before the conrefpush step in the pre-processing stage.

Runs an Ant target before the copy-files step in the pre-processing stage.

Runs an Ant target before the copy-flag step in the pre-processing stage.

Runs an Ant target before the copy-html step in the pre-processing stage.

Runs an Ant target before the copy-image step in the pre-processing stage.

## depend.preprocess.copy-subsidiary.pre Runs an Ant target before the copy-

subsidiary step in the pre-processing stage.

## depend.preprocess.debug-filter.pre

## depend.preprocess.gen-list.pre

## depend.preprocess.keyref.pre

## depend.preprocess.maplink.pre

## depend.preprocess.mappull.pre

## depend.preprocess.mapref.pre

## depend.preprocess.move-metaentries.pre depend.preprocess.post

## depend.preprocess.pre

## depend.preprocess.topicpull.pre

## depend.preprocess2.maps.post

## depend.preprocess2.maps.pre

## depend.preprocess2.topics.post

## depend.preprocess2.topics.pre

## dita.basedir-resource-directory dita.catalog.plugin-info dita.conductor.lib.import dita.conductor.plugin dita.conductor.target

## dita.conductor.target.relative

## dita.conductor.transtype.check

<!-- image -->

Runs an Ant target before the debug-filter step in the pre-processing stage. Runs an Ant target before the gen-list step in the pre-processing stage. Runs an Ant target before the keyref step in the pre-processing stage. Runs an Ant target before the maplink step in the pre-processing stage. Runs an Ant target before the mappull step in the pre-processing stage. Runs an Ant target before the mapref step in the pre-processing stage. Runs an Ant target before the move-metaentries step in the pre-processing stage. Runs an Ant target after the pre-processing stage. Runs an Ant target before the pre-processing stage. Runs an Ant target before the topicpull step in the pre-processing stage. Runs an Ant target after pre-processing maps Runs an Ant target before pre-processing maps Runs an Ant target after pre-processing topics Runs an Ant target before pre-processing topics Flag to use basedir as resource directory Plug-in XML catalog information Adds a Java library to the DITA-OT classpath. Ant conductor plug-in information Adds an Ant import to the main Ant build file. Attention: This extension point is deprecated; use ant.import instead. Adds an Ant import to the main Ant build file. Tip: As of DITA-OT 3.0, the ant.import extension point can be used instead. Adds a new value to the list of valid transformation types. Tip: This extension point is still supported

for backwards compatibility, but since DITA-

## dita.html.extensions

OT 2.1, any new customizations should instead use the &lt;transtype&gt; element in the Plug-in descriptor file to define a new transformation.

HTML file extension

dita.image.extensions Image file extension

dita.parser Custom DITA parser

dita.preprocess.conref.param Content reference XSLT parameters

dita.preprocess.debug-filter.param Debug filter module parameters

dita.preprocess.map-reader.param Debug filter module parameters

dita.preprocess.mappull.param Map pull XSLT parameters

dita.preprocess.mapref.param Map reference XSLT parameters

dita.preprocess.topic-reader.param Debug filter module parameters

dita.preprocess.topicpull.param Topic pull XSLT parameters

dita.resource.extensions Resource file extension

dita.specialization.catalog

## dita.specialization.catalog.relative

dita.transtype.print Adds the content of a catalog file to the main DITA-OT catalog file.

<!-- image -->

Attention: This extension point is deprecated; use dita.specialization.catalog.relative instead.

Adds the content of a catalog file to the main DITA-OT catalog file.

Defines a transformation as a print type.

dita.xsl.conref Content reference XSLT import

dita.xsl.maplink Map link XSLT import

dita.xsl.mappull Map pull XSLT import

dita.xsl.mapref Map reference XSLT import

dita.xsl.messages Adds new diagnostic messages to DITA-OT.

dita.xsl.strings Generated text

dita.xsl.topicpull Topic pull XSLT import

init.template Init subcommand template

package.support.email

package.support.name

package.version Specifies the e-mail address of the person who provides support for the DITA-OT plugin.

Specifies the person who provides support for the DITA-OT plug-in.

Specifies the version of the DITA-OT plug-in.

Related reference

Pre-processing extension points on page 114

You can use these extension points to run an Ant target before or after the pre-processing

stage. If necessary, you can also run an Ant target before a specific pre-processing step - but this approach is not recommended. Version and support information on page 118 You can use these extension points to define version and support information for a plugin. Currently, DITA-OT does not do anything with this information, but it might do so in the future. General extension points on page 113 These extension points enable you to extend DITA-OT. You can add Ant targets or imports;

add a Java library to the classpath parameter; add a new transformation type; extend a catalog file; add new diagnostic messages, and more.

## Extension points in org.dita.pdf2

Certain extension points are specific to the PDF transformation (formerly known as "PDF2").

| depend.org.dita.pdf2.format         | Formatting target                                                                                                                       |
|-------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| depend.org.dita.pdf2.format.post    | Formatting post-target                                                                                                                  |
| depend.org.dita.pdf2.format.pre     | Formatting pre-target                                                                                                                   |
| depend.org.dita.pdf2.index          | Indexing target                                                                                                                         |
| depend.org.dita.pdf2.init.pre       | Initialization pre-target                                                                                                               |
| dita.conductor.pdf2.formatter.check | Formatter check                                                                                                                         |
| dita.conductor.pdf2.param           | Pass parameters to the PDF transformation.                                                                                              |
| dita.xsl.xslfo                      | Overrides the default PDF transformation. The referenced XSL file is integrated directly into the XSLT step that generates the XSL- FO. |
| dita.xsl.xslfo.i18n-postprocess     | PDF I18N postprocess import                                                                                                             |
| org.dita.pdf2.catalog.relative      | Adds the content of a catalog file to the main catalog file for the PDF plug-in.                                                        |
| org.dita.pdf2.xsl.topicmerge        | PDF2 topic merge XSLT import                                                                                                            |

## Extension points in org.dita.xhtml

The org.dita.xhtml plug-in provides shared extension points that can be used to modify processing in HTML-based transformation types such as Eclipse help, HTML Help, and XHTML.

## dita.conductor.html.param

Pass parameters to the HTML and HTML

## dita.conductor.xhtml.param

Help transformations.

Pass parameters to the XHTML and Eclipse

## dita.conductor.xhtml.toc.param

Help transformations.

Pass parameters to the XSLT step that

## dita.xsl.html.cover

generates the XHTML table of contents

(TOC).

Overrides the default HTML cover page

generation process.

## dita.xsl.htmltoc

## dita.xsl.xhtml

## Extension points in org.dita.html5

In addition to the extension points provided by common processing and those shared by with other HTML-based transformations, the org.dita.html5 plug-in provides extension points that are specific to the HTML5 transformation.

| dita.conductor.html5.param     | Pass parameters to the HTML5 transformation.                                                                                    |
|--------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| dita.conductor.html5.toc.param | Pass parameters to the XSLT step that generates the HTML5 table of contents (TOC).                                              |
| dita.xsl.html5                 | Overrides the default HTML5 transformation. The referenced file is integrated directly into the XSLT step that generates HTML5. |
| dita.xsl.html5.cover           | Overrides the default HTML5 cover page generation process.                                                                      |
| dita.xsl.html5.toc             | Overrides the default XSLT step that generates the HTML5 table of contents (TOC).                                               |

## Extension points in org.dita.htmlhelp

Certain extension points are specific to the HTML Help transformation.

## dita.xsl.htmlhelp.map2hhc

## dita.xsl.htmlhelp.map2hhp

Overrides the default XSLT step that generates the HTML Help contents (.hhc) file.

Overrides the default XSLT step that generates the HTML Help project (.hhp) file.

## Extension points in org.dita.eclipsehelp

Certain extension points are specific to the Eclipse Help transformation.

| dita.conductor.eclipse.toc.param   | Pass parameters to the XSLT step that generates the Eclipse Help table of contents (TOC).   |
|------------------------------------|---------------------------------------------------------------------------------------------|
| dita.map.eclipse.index.pre         | Runs an Ant target before the Eclipse index extraction process.                             |
| dita.xsl.eclipse.plugin            | Overrides the default XSLT step that generates the plugin.xml file for Eclipse Help.        |

Overrides the default XSLT step that generates the HTML table of contents (TOC).

Overrides the default HTML or XHTML transformation, including HTML Help and Eclipse Help. The referenced file is integrated directly into the XSLT step that generates XHTML.

dita.xsl.eclipse.toc Overrides the default XSLT step that generates the Eclipse Help table of contents (TOC).

## Extension points in org.lwdita

The org.lwdita plug-in provides extension points to modify Markdown processing.

## dita.xsl.markdown

Markdown overrides XSLT import

## Extension points in org.dita.validate

The org.dita.validate plug-in provides extension points to modify the validation routines that run with the dita validate subcommand.

depend.validate Defines an Ant target to run with the dita validate subcommand after pre-processing.

## Chapter 9

## Markdown formats

## Topics:

- Markdown DITA syntax
- MDITA syntax
- Format comparison
- Markdown schemas
- Custom schemas

The following topics show how DITA XML constructs are represented in Markdown and MDITA, provide details on common syntax, differences between the markdown and mdita formats, and describe additional configuration options.

## Related information

Markdown input Preview support for Lightweight DITA

## Markdown DITA syntax

In 2015, the original DITA-OT Markdown plug-in introduced a series of conventions to convert Markdown content to DITA, and vice-versa. This Markdown flavor was called "Markdown DITA". The markdown format adds several complementary constructs to represent DITA content in Markdown, beyond those proposed for the MDITA format in the Lightweight DITA specification drafts.

To add a Markdown topic to a DITA publication, create a topic reference in your map and set the @format attribute to markdown. This allows the toolkit to recognize the source file as Markdown and convert it to DITA:

```
<map> <topicref href="markdown-dita-topic.md" format="markdown"/> </map>
```

In this case, the first paragraph in the topic is treated as a body paragraph, and each heading level generates a nested topic.

The Markdown DITA format uses CommonMark as the underlying markup language, with several extensions as noted below. Markdown DITA files must be UTF-8 encoded.

The following Markdown constructs are parsed differently when the @format attribute is set to markdown.

## Titles and document structure

Each heading level generates a topic and associated title:

```
# Topic title ## Nested topic title <topic id="topic_title"> <title>Topic title</title> <topic id="nested_topic_title"> <title>Nested topic title</title> </topic> </topic>
```

Pandoc header attributes or PHP Markdown Extra special attributes can be used to define id or outputclass attributes:

```
# Topic title {#carrot .juice audience=novice}
```

```
<topic id="carrot" outputclass="juice" audience="novice"> <title>Topic title</title>
```

If topic ID is not defined using header attributes, the ID is generated from title contents.

If the Markdown document doesn't contain a level 1 heading, one is generated based on YAML metadata or from the document file name.

## Topic content

In Markdown DITA documents, all paragraphs appear inside the body element.

```
# Topic title First paragraph.
```

Second paragraph.

```
<topic id="topic_title"> <title>Topic title</title> <body> <p>First paragraph.</p> <p>Second paragraph.</p> </body>
```

```
</topic>
```

## Specialization types

The following class values in header attributes have a special meaning on level 1 headings:

- concept
- task
- reference

They can be used to change the Markdown DITA topic type to one of the built-in structural specialization types.

```
# Task {.task} Context 1. Command Info. <task id="task"> <title>Task </title> <taskbody> <context> <p>Context</p> </context> <steps> <step> <cmd>Command</cmd> <info> <p>Info.</p> </info> </step> </steps> </taskbody> </task>
```

The other way to use specialization types is by defining a schema for the document.

## Sections

The following class values in header attributes have a special meaning on heading levels other than 1:

- section
- example

They are used to generate section and example elements:

```
# Topic title ## Section title {.section}
```

```
## Example title {.example} <topic id="topic_title"> <title>Topic title</title> <body> <section> <title>Section title</title> </section> <example> <title>Example title</title> </example> </body> </topic>
```

## Tables

Tables use the MultiMarkdown table extension format:

```
| First Header | Second Header | Third Header | | ------------ | :-----------: | -----------: | | Content | _Long Cell_ || | Content | **Cell** | Cell |
```

Tables in Markdown DITA files are converted to the OASIS exchange table model:

```
<table> <tgroup cols="3"> <colspec colname="col1" colnum="1"/> <colspec colname="col2" colnum="2"/> <colspec colname="col3" colnum="3"/> <thead> <row> <entry colname="col1">First Header</entry> <entry align="center" colname="col2">Second Header</entry> <entry align="right" colname="col3">Third Header</entry> </row> </thead> <tbody> <row> <entry colname="col1">Content</entry> <entry align="center" namest="col2" nameend="col3" colname="col2"><i>Long Cell</i></entry> </row> <row> <entry colname="col1">Content</entry> <entry align="center" colname="col2"><b>Cell</b></entry> <entry align="right" colname="col3">Cell</entry> </row> </tbody> </tgroup> </table>
```

Table cells may only contain inline content and column spans; block content and row spans are not supported in Markdown DITA.

## Notes

Notes can be written using the syntax defined in the Material for MkDocs admonition extension.

Note: Requires DITA-OT 4.1 or newer.

```
!!! note
```

```
Note content.
```

```
<note> <p>Note Content.</p> </note>
```

Different note types can be defined by changing the type qualifier keyword.

```
!!! info Info content.
```

```
<note type="info"> <p>Info Content.</p> </note>
```

## Markdown DITA map syntax

DITA maps can be written in Markdown using standard Markdown syntax for links and lists.

Note: Requires DITA-OT 4.1 or newer.

In Markdown DITA, maps use the schema key in the YAML front matter block to define the file as a map:

```
--- $schema: urn:oasis:names:tc:dita:xsd:map.xsd --- # Map title - [Topic title](topic.md) - [Nested title](nested.md)
```

```
<map> <title>Map Title</title> <topicref href="topic.dita" navtitle="Topic title"> <topicref href="nested.dita" navtitle="Nested title"/> </topicref> </map>
```

Unordered list items create &lt;topicref&gt; elements, and ordered list items create &lt;topicref&gt; elements with collection-type="sequence".

## Key definitions

Keys can be defined using standard Markdown syntax for link reference definitions.

```
--- $schema: urn:oasis:names:tc:dita:xsd:map.xsd --- [key-name]: topic.md
```

```
<map> <keydef href="topic.dita" navtitle="Topic title"/> </map>
```

Note that unlike in XML DITA, Markdown doesn't support defining keys in topic references.

## Relationship tables

Relationship tables are tables with links inside cells.

```
--- $schema: urn:oasis:names:tc:dita:xsd:map.xsd --- | [Help](topic.md) | | | ----------------- | ------------------------- | | [Topic](topic.md) | [Reference](reference.md) |
```

```
<map> <reltable> <relheader> <relcolspec> <topicref href="help.dita"/> </relcolspec> <relcolspec/> </relheader> <relrow> <relcell> <topicref href="topic.dita"/> </relcell> <relcell> <topicref href="reference.dita"/> </relcell> </relrow> </reltable> </map>
```

## HTML

Raw HTML blocks are supported with some limitations.

```
<figure> <img src="image1.png"> <img src="image2.png"> </figure> <fig> <image href="image1.png"/> <image href="image2.png"/> </fig>
```

HTML elements are converted to the equivalent DITA elements.

The current implementation has several limitations:

1. All open tags must be closed in the same block.

If the tags are not opened in the same block, the output will not be as expected. (Close any open block tags before adding empty lines.)

```
<figure> <img src="image1.png"> Interlaced Markdown. <img src="image2.png"> </figure>
```

```
<fig>
```

```
<image href="image1.png"/> </fig> <p>Interlaced Markdown.</p> <image href="image2.png"/>
```

## DITA

Raw DITA blocks are supported with some limitations.

```
<sl> <sli> Simple list item </sli>
```

```
</sl>
```

```
<sl> <sli> </sli>
```

```
Simple list item </sl>
```

The current implementation has several limitations:

1. All open tags must be closed in the same DITA block.

If the tags are not opened in the same block, the output will not be as expected. (Close any open block tags before adding empty lines.)

```
<sl> <sli> Simple list item </sli>
```

```
</sl>
```

```
<sl> <sli></sli> </sl>
```

```
<p>Simple list item</p>
```

2. DITA tables are not supported because of the tag name conflict with HTML.

(Use the MultiMarkdown table extension format, or HTML tables instead.)

## Common syntax

The following common Markdown constructs are processed in the same way for both mdita and markdown topics.

## Hard line breaks

A line break that is preceded by two or more spaces is parsed as a hard line break. Because DITA doesn't have a &lt;br&gt; element for line break, hard line breaks are converted into &lt;? linebreak?&gt; processing instructions.

```
foo·· baz
```

```
<p>foo<?linebreak?>baz</p>
```

The LwDITA plug-in contains extensions for HTML5 and PDF outputs to generate line breaks.

## Links

The format of local link targets is detected based on file name extension. The following extensions are treated as DITA files:

| extension   | format   |
|-------------|----------|
| .dita       | dita     |
| .xml        | dita     |
| .md         | markdown |
| .markdown   | markdown |

All other link targets detect the format from the file name extension and are treated as non-DITA files. Absolute link targets are treated as external scope links:

```
[Markdown](test.md) [DITA](test.dita) [HTML](test.html) [External](http://www.example.com/test.html)
```

```
<xref href="test.md">Markdown</xref> <xref href="test.dita">DITA</xref> <xref href="test.html" format="html">HTML</xref> <xref href="http://www.example.com/test.html" format="html" scope="external">External</xref>
```

Links to DITA or Markdown files use the URI-based addressing as defined in the DITA specification, not HTML5 linking. This means that links to non-topic elements follow the DITA fragment identifier syntax:

[Section](filename.md#topicID/sectionID)

```
<xref href="filename.md#topicID/sectionID">Section</xref>
```

## Images

Images used in inline content are processed with inline placement. If a block-level image contains a title, it is treated as an image wrapped in a figure element:

```
An inline ![Alt](test.jpg).
```

```
![Alt](test.jpg) ![Alt](test.jpg 'Title')
```

```
<p>An inline <image href="test.jpg"><alt>Alt</alt></image>.</p> <image href="test.jpg" placement="break"> <alt>Alt</alt> </image> <fig> <title>Title</title> <image href="test.jpg"> <alt>Alt</alt> </image> </fig>
```

## Key references

Keys can be referenced using standard Markdown syntax for shortcut reference links:

```
[key] [link text][key] ![image-key] <xref keyref="key"/> <xref keyref="key">link text</xref> <image keyref="image-key"/>
```

## Inline

The following inline elements are supported:

```
**bold** _italic_ `code`
```

```
<b>bold</b> <i>italic</i>
```

```
<codeph>code</codeph>
```

## Lists

Standard Markdown syntax is used for both ordered (numbered) and unordered (bulleted) lists.

Unordered list items can be marked up using either asterisks "*" or hyphens "-" as list markers:

```
* one * two - three - four
```

```
<ul> <li>one</li> <li>two <ul> <li>three</li> <li>four</li> </ul> </li>
```

```
</ul>
```

Ordered lists use either numbers or number signs "#", followed by a period:

```
1. one 2. two #. three #. four
```

```
<ol> <li>one</li> <li>two <ol> <li>four</li> </ol>
```

```
<li>three</li> </li>
```

Note: Markdown DITA supports both loose and tight list spacing (with no blank lines between list items). MDITA treats all lists as loose, and wraps each list item in a paragraph (&lt;li&gt;&lt;p&gt;item&lt;/p&gt;&lt;/li&gt;).

Definition lists use the PHP Markdown Extra format with a single-line term followed by a colon and the definition:

```
Term : Definition. <dl> <dlentry> <dt>Term</dt> <dd>Definition.</dd> </dlentry> </dl>
```

Each definition list entry must have only one term and contain only inline content.

## Metadata

A YAML metadata block as defined in the pandoc\_metadata\_block extension can be used to specify metadata elements for the DITA prolog.

The supported elements are:

- author
- source
- publisher
- permissions
- audience
- category
- keyword
- resourceid

Any unrecognized keys are output using the &lt;data&gt; element.

```
--- author: - Author One - Author Two source: Source publisher: Publisher permissions: Permissions audience: Audience category: Category keyword: - Keyword1 - Keyword2 resourceid: - Resourceid1 - Resourceid2 workflow: review --- # Sample with YAML header
```

```
<title>Sample with YAML header</title>
```

```
<prolog>
```

```
<author>Author One</author> <author>Author Two</author> <source>Source</source> <publisher>Publisher</publisher> <permissions view="Permissions"/> <metadata> <audience audience="Audience"/> <category>Category</category> <keywords> <keyword>Keyword1</keyword> <keyword>Keyword2</keyword> </keywords> </metadata> <resourceid appid="Resourceid1"/> <resourceid appid="Resourceid2"/> <data name="workflow" value="review"/> </prolog>
```

## MDITA syntax

In 2017, the Markdown plug-in was superseded by the LwDITA plug-in, which was bundled with DITA-OT 3.0, and added new formats for Lightweight DITA. The mdita format implements the subset of Markdown features proposed in the latest specification drafts, but differs in some ways from the original Markdown DITA format.

To apply the stricter LwDITA-specific processing to a Markdown topic, create a topic reference in your map and set the @format attribute to mdita:

```
<map>
```

```
<topicref href="mdita-topic.md" format="mdita"/> </map>
```

In this case, the first paragraph in the topic is treated as a short description, and tables are converted to DITA &lt;simpletable&gt; elements.

The MDITA format uses CommonMark as the underlying markup language. MDITA files must be UTF-8 encoded.

The MDITA parser processes topics according to the MDITA "Extended profile" proposed for LwDITA. The "Core profile" can be enabled for custom parser configurations.

The following Markdown constructs are parsed differently when the @format attribute is set to mdita.

## Titles and document structure

The first heading level generates a topic and the second heading level a section:

```
# Topic title ## Section title <topic id="topic_title"> <title>Topic title</title> <body> <section> <title>Section title</title> </section> </body> </topic>
```

The ID is generated automatically from the title content.

## Topic content

The first paragraph is treated as a &lt;shortdesc&gt; element.

```
# Topic title First paragraph. Second paragraph.
```

```
<topic id="topic_title"> <title>Topic title</title> <body> <p>Second paragraph.</p> </body>
```

```
<shortdesc>First paragraph.</shortdesc> </topic>
```

## Tables

Tables use the MultiMarkdown table extension format:

| &#124; First Header &#124; ------------   | &#124; Second Header &#124; :-----------:   | &#124; Third Header &#124; -----------:   |
|-------------------------------------------|---------------------------------------------|-------------------------------------------|
| &#124; Content                            | &#124; _Cell_                               | &#124; Cell                               |
| &#124; Content                            | &#124; **Cell**                             | &#124; Cell                               |

Tables in MDITA files are converted to DITA &lt;simpletable&gt; elements:

```
<simpletable> <sthead> <stentry> <p>First Header</p></stentry> <stentry> <p>Second Header</p></stentry> <stentry> <p>Third Header</p></stentry> </sthead> <strow> <stentry> <p>Content</p></stentry> <stentry> <p><i>Cell</i></p></stentry> <stentry> <p>Cell</p></stentry> </strow> <strow> <stentry> <p>Content</p></stentry> <stentry> <p><b>Cell</b></p></stentry> <stentry> <p>Cell</p></stentry> </strow> </simpletable>
```

Note Cell alignment information is not preserved, as the @align attribute is are not available for &lt;simpletable&gt; elements.

Table cells may only contain inline content.

## MDITA map syntax

DITA maps can be written in MDITA using standard Markdown syntax for links and lists.

Note: Requires DITA-OT 4.1 or newer.

In MDITA, maps use the file name extension mditamap to define the file as a map:

```
# Map title - [Topic title](topic.md)
```

```
- [Nested title](nested.md)
```

```
<title>Map Title</title> <topicref href="topic.dita" navtitle="Topic title"> <topicref href="nested.dita" navtitle="Nested title"/> </topicref>
```

```
<map> </map>
```

In MDITA, both ordered and unordered list items create &lt;topicref&gt; elements.

## Common syntax

The following common Markdown constructs are processed in the same way for both mdita and markdown topics.

## Hard line breaks

A line break that is preceded by two or more spaces is parsed as a hard line break. Because DITA doesn't have a &lt;br&gt; element for line break, hard line breaks are converted into &lt;? linebreak?&gt; processing instructions.

```
foo·· baz
```

```
<p>foo<?linebreak?>baz</p>
```

The LwDITA plug-in contains extensions for HTML5 and PDF outputs to generate line breaks.

## Links

The format of local link targets is detected based on file name extension. The following extensions are treated as DITA files:

| extension   | format   |
|-------------|----------|
| .dita       | dita     |
| .xml        | dita     |
| .md         | markdown |
| .markdown   | markdown |

All other link targets detect the format from the file name extension and are treated as non-DITA files. Absolute link targets are treated as external scope links:

```
[Markdown](test.md) [DITA](test.dita) [HTML](test.html) [External](http://www.example.com/test.html)
```

```
<xref href="test.md">Markdown</xref>
```

```
<xref href="test.dita">DITA</xref> <xref href="test.html" format="html">HTML</xref> <xref href="http://www.example.com/test.html" format="html" scope="external">External</xref>
```

Links to DITA or Markdown files use the URI-based addressing as defined in the DITA specification, not HTML5 linking. This means that links to non-topic elements follow the DITA fragment identifier syntax:

```
[Section](filename.md#topicID/sectionID)
```

```
<xref href="filename.md#topicID/sectionID">Section</xref>
```

## Images

Images used in inline content are processed with inline placement. If a block-level image contains a title, it is treated as an image wrapped in a figure element:

```
An inline ![Alt](test.jpg).
```

```
![Alt](test.jpg) ![Alt](test.jpg 'Title')
```

```
<p>An inline <image href="test.jpg"><alt>Alt</alt></image>.</p> <image href="test.jpg" placement="break"> <alt>Alt</alt> </image> <fig> <title>Title</title> <image href="test.jpg"> <alt>Alt</alt> </image> </fig>
```

## Key references

Keys can be referenced using standard Markdown syntax for shortcut reference links:

```
[key] [link text][key] ![image-key]
```

```
<xref keyref="key"/>
```

```
<xref keyref="key">link text</xref> <image keyref="image-key"/>
```

## Inline

The following inline elements are supported:

```
**bold** _italic_ `code`
```

```
<b>bold</b> <i>italic</i>
```

```
<codeph>code</codeph>
```

## Lists

Standard Markdown syntax is used for both ordered (numbered) and unordered (bulleted) lists.

Unordered list items can be marked up using either asterisks "*" or hyphens "-" as list markers:

```
* one * two - three - four
```

```
<ul> <li>one</li> <li>two <ul> <li>three</li> <li>four</li> </ul> </li>
```

```
</ul>
```

Ordered lists use either numbers or number signs "#", followed by a period:

```
1. one 2. two #. three #. four
```

```
<ol> <li>one</li> <li>two <ol> <li>four</li> </ol> </li>
```

```
<li>three</li> </ol>
```

Note: Markdown DITA supports both loose and tight list spacing (with no blank lines between list items). MDITA treats all lists as loose, and wraps each list item in a paragraph (&lt;li&gt;&lt;p&gt;item&lt;/p&gt;&lt;/li&gt;).

Definition lists use the PHP Markdown Extra format with a single-line term followed by a colon and the definition:

```
Term
```

```
: Definition.
```

```
<dl> <dlentry> <dt>Term</dt> </dlentry>
```

```
<dd>Definition.</dd> </dl>
```

Each definition list entry must have only one term and contain only inline content.

## Metadata

A YAML metadata block as defined in the pandoc\_metadata\_block extension can be used to specify metadata elements for the DITA prolog.

The supported elements are:

- author
- source
- publisher
- permissions
- audience
- category
- keyword
- resourceid

Any unrecognized keys are output using the &lt;data&gt; element.

```
--- author: - Author One - Author Two source: Source publisher: Publisher permissions: Permissions audience: Audience category: Category keyword: - Keyword1 - Keyword2 resourceid: - Resourceid1 - Resourceid2 workflow: review ---
```

```
# Sample with YAML header <title>Sample with YAML header</title> <prolog> <author>Author One</author> <author>Author Two</author> <source>Source</source> <publisher>Publisher</publisher> <permissions view="Permissions"/> <metadata> <audience audience="Audience"/> <category>Category</category> <keywords> <keyword>Keyword1</keyword> <keyword>Keyword2</keyword> </keywords> </metadata> <resourceid appid="Resourceid1"/> <resourceid appid="Resourceid2"/> <data name="workflow" value="review"/> </prolog>
```

## Format comparison

Although the original Markdown DITA format and the MDITA format for LwDITA share some common syntax, there are several differences to consider when choosing which format to use.

- In 2015, the original DITA-OT Markdown plug-in introduced a series of conventions to convert Markdown content to DITA, and vice-versa. This Markdown flavor was called "Markdown DITA". The markdown format adds several complementary constructs to represent DITA content in Markdown, beyond those proposed for the MDITA format in the Lightweight DITA specification drafts.
- In 2017, the Markdown plug-in was superseded by the LwDITA plug-in, which was bundled with DITA-OT 3.0, and added new formats for Lightweight DITA. The mdita format implements the subset of Markdown features proposed in the latest specification drafts, but differs in some ways from the original Markdown DITA format.

The following table provides an overview of differences between the markdown and mdita formats.

| Features                   | Markdown DITA                   | MDITA (LwDITA)                       |
|----------------------------|---------------------------------|--------------------------------------|
| DITA map @format attribute | markdown or md                  | mdita                                |
| LwDITA                     | -                               | ✔                                    |
| First ¶                    | Body ¶                          | Short description                    |
| Subheadings                | Nested topics                   | Sections                             |
| Topic IDs                  | Special attributes or title     | Generated from title                 |
| Output class               | Special attributes block        | @outputclass attribute in HDITA tag  |
| Profiling attributes       | Special attributes block        | @data-props attribute in HDITA tag   |
| Topic types                | Special attributes block        | -                                    |
| Schemas                    | YAML frontmatter                | -                                    |
| Tables                     | OASIS exchange table model 1 1  | DITA <simpletable>                   |
| Cell alignment             | ✔                               | -                                    |
| Sections                   | Defined via attributes          | Level 2 (##) headers                 |
| Examples                   | Defined via attributes          | -                                    |
| Notes                      | MkDocs Material admonitions     | HDITA <div data- class="note"> tag   |
| Markdown maps              | Map schema                      | .mditamap extension                  |
| Maps: topic sequences      | OL in Markdown map              | -                                    |
| Maps: key definitions      | Link reference definition       | HDITA <div data- class="keydef"> tag |
| Maps: reltables            | MultiMarkdown tables with links | -                                    |

| Features                 | Markdown DITA                   | MDITA (LwDITA)             |
|--------------------------|---------------------------------|----------------------------|
| Key references in topics | ✔ Shortcut reference links      | ✔ Shortcut reference links |
| List spacing             | loose or tight (no blank lines) | loose only (¶ per item)    |
| Raw DITA                 | ✔                               | -                          |

## Related information

Markdown output

Markdown input

## Markdown schemas

Starting with version 5.0 of the LwDITA plug-in, the MarkdownReader class supports a new $schema key in the YAML front matter block. This key can be used to define parsing options in topic files for more control over how Markdown content is converted to DITA.

Note: Requires DITA-OT 4.1 or newer.

```
--- $schema: urn:oasis:names:tc:dita:xsd:concept.xsd --- # Concept title Shortdesc content. Body content.
```

The $schema value is a URI that is mapped to a parser configuration. This defines how the document should be parsed, i.e. which Markdown flavor it uses. The Markdown schema definition is similar to an XML document type declaration or &lt;?xml-model?&gt; processing instruction where the document defines how it should be optionally validated.

Note: The schema URI resembles a reference to an XML Schema Definition or RELAX NG schema, but no validation is currently performed.

The $schema key must be the first key in the YAML header.

The following schemas are built in to the org.lwdita plug-in.

## DITA topic

- urn:oasis:names:tc:dita:xsd:topic.xsd
- urn:oasis:names:tc:dita:xsd:topic.rng

## DITA concept

- urn:oasis:names:tc:dita:xsd:concept.xsd
- urn:oasis:names:tc:dita:xsd:concept.rng

## DITA task

- urn:oasis:names:tc:dita:xsd:task.xsd
- urn:oasis:names:tc:dita:xsd:task.rng

## DITA reference

- urn:oasis:names:tc:dita:xsd:reference.xsd
- urn:oasis:names:tc:dita:xsd:reference.rng

## DITA map

```
· urn:oasis:names:tc:dita:xsd:map.xsd · urn:oasis:names:tc:dita:xsd:map.rng
```

## Lightweight DITA topic extended profile

```
· urn:oasis:names:tc:mdita:xsd:topic.xsd · urn:oasis:names:tc:mdita:rng:topic.rng · urn:oasis:names:tc:mdita:extended:xsd:topic.xsd
```

- urn:oasis:names:tc:mdita:extended:rng:topic.rng

## Lightweight DITA topic core profile

```
· urn:oasis:names:tc:mdita:core:xsd:topic.xsd · urn:oasis:names:tc:mdita:core:rng:topic.rng
```

## Custom schemas

You can create a custom plug-in to set different configuration options for Markdown parsing and conversion to DITA. Custom Markdown schema configurations can be defined using the Java ServiceLoader class.

The service type interface com.elovirta.dita.markdown.SchemaProvider has two methods:

- isSupportedSchema(URI) - check whether schema URI is supported by this provider.
- createMarkdownParser(URI) - create MarkdownParser instance for given schema. We suggest returning a configured MarkdownParserImpl instance.

## Example

Sample customization for urn:acme:dita:custom schema.

Create a src/main/java/com/acme/AcmeSchemaProvider.java class that extends SchemaProvider to define a scheme and what customization options it uses:

```
package com.acme; import com.elovirta.dita.markdown.DitaRenderer; import com.elovirta.dita.markdown.MarkdownParser; import com.elovirta.dita.markdown.MarkdownParserImpl; import com.elovirta.dita.markdown.SchemaProvider; import com.vladsch.flexmark.ext.abbreviation.AbbreviationExtension; import com.vladsch.flexmark.ext.anchorlink.AnchorLinkExtension; import com.vladsch.flexmark.ext.attributes.AttributesExtension; import com.vladsch.flexmark.ext.autolink.AutolinkExtension; import com.vladsch.flexmark.ext.definition.DefinitionExtension; import com.vladsch.flexmark.ext.footnotes.FootnoteExtension; import com.vladsch.flexmark.ext.gfm.strikethrough.StrikethroughSubscriptExtension; import com.vladsch.flexmark.ext.ins.InsExtension; import com.vladsch.flexmark.ext.jekyll.tag.JekyllTagExtension; import com.vladsch.flexmark.ext.superscript.SuperscriptExtension; import com.vladsch.flexmark.ext.tables.TablesExtension; import com.vladsch.flexmark.ext.yaml.front.matter.YamlFrontMatterExtension; import com.vladsch.flexmark.parser.Parser; import com.vladsch.flexmark.util.data.MutableDataSet; import java.net.URI; import static java.util.Arrays.asList;
```

```
public class AcmeSchemaProvider implements SchemaProvider { private static final URI SCHEMA = URI.create("urn:acme:dita:custom.xsd"); @Override public boolean isSupportedSchema(URI schema) { return SCHEMA.equals(schema); } @Override public MarkdownParser createMarkdownParser(URI schema) { return new MarkdownParserImpl(new MutableDataSet() // See https://github.com/vsch/flexmark-java/wiki/Extensions .set(Parser.EXTENSIONS, asList( AbbreviationExtension.create(), AnchorLinkExtension.create(), AttributesExtension.create(), FootnoteExtension.create(), InsExtension.create(), JekyllTagExtension.create(), SuperscriptExtension.create(), TablesExtension.create(), AutolinkExtension.create(), YamlFrontMatterExtension.create(), DefinitionExtension.create(), StrikethroughSubscriptExtension.create())) .set(DefinitionExtension.TILDE_MARKER, false) .set(TablesExtension.COLUMN_SPANS, true) .set(TablesExtension.APPEND_MISSING_COLUMNS, false) .set(TablesExtension.DISCARD_EXTRA_COLUMNS, true) .set(TablesExtension.HEADER_SEPARATOR_COLUMN_MATCH, true) // See https://github.com/jelovirt/org.lwdita/wiki/Customschemas .set(DitaRenderer.FIX_ROOT_HEADING, false) .set(DitaRenderer.SHORTDESC_PARAGRAPH, false) .set(DitaRenderer.ID_FROM_YAML, false) .set(DitaRenderer.LW_DITA, false) .set(DitaRenderer.SPECIALIZATION, false) .set(DitaRenderer.SPECIALIZATION_CONCEPT, false) .set(DitaRenderer.SPECIALIZATION_TASK, false) .set(DitaRenderer.SPECIALIZATION_REFERENCE, false) .toImmutable()); } }
```

To make AcmeSchemaProvider discoverable, create a provider configuration file src/test/ resources/META-INF/services/com.elovirta.dita.markdown.SchemaProvider:

```
com.acme.AcmeSchemaProvider
```

A sample project is available in the org.lwdita-sample GitHub project repository. It contains a Gradle build to compile the code and package it into a DITA-OT plug-in.

The following configuration options can be specified in custom schemas:

## Parsing

| Static Field                        | Default                             | Description                                                                           |
|-------------------------------------|-------------------------------------|---------------------------------------------------------------------------------------|
| DitaRenderer.FIX_ROOT_HEADING false | DitaRenderer.FIX_ROOT_HEADING false | If root heading is missing, generate based on title key from YAML header or filename. |
| DitaRenderer.RAW_DITA               | true                                | Support raw DITA in Markdown.                                                         |

## Conversion to DITA

| Static Field                                | Default                                     | Description                                                                                    |
|---------------------------------------------|---------------------------------------------|------------------------------------------------------------------------------------------------|
| DitaRenderer.SHORTDESC_PARAGRAPH false      | DitaRenderer.SHORTDESC_PARAGRAPH false      | Convert first paragraph to shortdesc.                                                          |
| DitaRenderer.TIGHT_LIST true                | DitaRenderer.TIGHT_LIST true                | Support tight lists.                                                                           |
| DitaRenderer.ID_FROM_YAML false             | DitaRenderer.ID_FROM_YAML false             | Use id key from YAML header for topic @id.                                                     |
| DitaRenderer.LW_DITA false                  | DitaRenderer.LW_DITA false                  | Convert to XDITA instead of DITA. Deprecated, use DitaRenderer.MDITA_EXTENDED_PROFILE instead. |
| DitaRenderer.SPECIALIZATIONfalse            | DitaRenderer.SPECIALIZATIONfalse            | Convert to concept/task/ reference if root heading has matching class.                         |
| DitaRenderer.SPECIALIZATION_CONCEPT false   | DitaRenderer.SPECIALIZATION_CONCEPT false   | Convert to DITA concept.                                                                       |
| DitaRenderer.SPECIALIZATION_TASK false      | DitaRenderer.SPECIALIZATION_TASK false      | Convert to DITA task.                                                                          |
| DitaRenderer.SPECIALIZATION_REFERENCE false | DitaRenderer.SPECIALIZATION_REFERENCE false | Convert to DITA concept.                                                                       |
| DitaRenderer.MDITA_CORE_PROFILE false       | DitaRenderer.MDITA_CORE_PROFILE false       | Parse as MDITA core profile and convert to XDITA.                                              |
| DitaRenderer.MDITA_EXTENDED_PROFILE false   | DitaRenderer.MDITA_EXTENDED_PROFILE false   | Parse as MDITA extended profile and convert to XDITA.                                          |
| DitaRenderer.MAP                            | false                                       | Convert to DITA map.                                                                           |

## Chapter 10

## License Information

## Topics:

- Third-party software

DITA Open Toolkit is released under the Apache License, Version 2.0.

Note: For information on the terms and conditions for use, reproduction, and distribution of DITA Open Toolkit, refer to the Apache License 2.0.

## Third-party software

DITA Open Toolkit uses third-party software components to provide certain features in the core toolkit, Java API, and bundled plug-ins.

## DITA-OT 4.4

DITA-OT core processing uses the following third-party software:

| Software                               | Version    | License                                                           |
|----------------------------------------|------------|-------------------------------------------------------------------|
| Ant                                    | 1.10.15    | Apache License 2.0                                                |
| Apache Commons Codec                   | 1.10       | Apache License 2.0                                                |
| Apache Commons IO                      | 2.19.0     | Apache License 2.0                                                |
| Apache XML Commons Resolver            | 1.2        | Apache License 2.0                                                |
| Guava                                  | 33.4.8-jre | Apache License 2.0                                                |
| ICU for Java (ICU4J)                   | 77.1       | ICU License                                                       |
| Jackson data binding library           | 2.19.0     | Apache License 2.0                                                |
| Logback Classic Module                 | 1.5.18     | Eclipse Public License 1.0, GNU Lesser General Public License 2.1 |
| Saxon-HE                               | 12.9       | Mozilla Public License 1.0                                        |
| Simple Logging Facade for Java (SLF4J) | 2.0.17     | MIT License                                                       |
| Xerces                                 | 2.12.2     | Apache License 2.0                                                |
| XML APIs                               | 1.4.01     | Apache License 2.0, W3C Document License                          |
| XML Resolver                           | 5.3.3      | Apache License 2.0                                                |

Note: The XML APIs library contains source code for SAX and DOM APIs, which each have their own licenses.

## PDF plug-in

The org.dita.pdf2 plug-in relies on additional third-party software to generate PDF output:

| Software               | Version   | License            |
|------------------------|-----------|--------------------|
| Apache Commons Logging | 1.0.4     | Apache License 2.0 |
| Apache XML Graphics    | 2.11      | Apache License 2.0 |
| Batik                  | 1.13      | Apache License 2.0 |
| FOP                    | 2.11      | Apache License 2.0 |

## Chapter 11

## DITA and DITA-OT resources

## Topics:

- Web-based resources
- Books
- Glossary

In addition to the DITA Open Toolkit documentation, there are other resources about DITA and DITA-OT that you might find helpful.

## Web-based resources

| There are many vital DITA resources online, including the DITA Users group and the DITA- OT project website at dita-ot.org.   | There are many vital DITA resources online, including the DITA Users group and the DITA- OT project website at dita-ot.org.                                                                                                                                                    |
|-------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| dita-ot.org                                                                                                                   | The DITA-OT project website provides information about the latest toolkit releases, including download links, release notes, and documentation for recent DITA-OT versions.                                                                                                    |
| DITA Users group                                                                                                              | The original dita-users group was founded in 2004 as a Yahoo! Group and moved to Groups.io in November 2019. The mailing list addresses the needs of DITA users at all levels of experience, from beginners to experts, and serves as a vital resource for the DITA community. |
| DITA-OT Discussions                                                                                                           | The DITA-OT Discussions forum on GitHub is a collaborative communication platform that allows members of the community to ask questions, share suggestions, upvote discussions to signal support, and mark questions as answered.                                              |
| DITA-OT Users group archive                                                                                                   | From 2013 to 2024, the DITA-OT Users group served as a general interest DITA- OT mailing list, for questions ranging from installation and getting started to specific overrides, plug-ins, and customizations. (Archived in favor of the DITA-OT Discussions forum.)          |
| DITA-OT project archive                                                                                                       | The DITA-OT project archive at dita- archive.xml.org provides news about earlier toolkit releases, and release notes for legacy versions.                                                                                                                                      |
| DITA Technical Committee                                                                                                      | The OASIS DITA Technical Committee develops the DITA standard.                                                                                                                                                                                                                 |

## Books

Several DITA-related publications include information on configuring and customizing DITA Open Toolkit with detailed examples on creating custom plug-ins for PDF output.

## DITA for Print: A DITA Open Toolkit Workbook (Second Edition, 2017)

Authored by Leigh W. White, DITA Specialist at IXIASOFT, and published by XML Press, DITA for Print walks readers through developing a PDF customization from scratch.

Here is an excerpt from the back cover:

DITA for Print is for anyone who wants to learn how to create PDFs using the DITA Open Toolkit without learning everything there is to know about XSL-FO, XSLT, or XPath, or even about the DITA Open Toolkit itself. DITA for Print is written for nonprogrammers, by a non-programmer, and although it is written for people who have a good understanding of the DITA standard, you don't need a technical background to get custom PDFs up and running quickly.

This is an excellent, long-needed resource that was initially developed in 2013 for DITA-OT 1.8.

The second edition has been revised to cover DITA Open Toolkit Version 2, including customizing the DITA 1.3 troubleshooting topic type, localization strings, bookmarks, and the new back-cover functionality.

## Important:

The first edition of DITA for Print recommended copying entire files from the PDF2 plug-in to your custom plug-in. The DITA-OT project - and the second edition of the book - do not recommend this practice.

Instead, you should copy only the specific attribute sets and templates that you want to override. Following this practice will more cleanly isolate your customizations from the DITA-OT code, which will make it easier for you to update your plug-ins to work with future versions of DITA-OT.

## DITA for Practitioners: Volume 1, Architecture and Technology (2012)

Authored by Eliot Kimber and published by XML Press, this seminal resource contains a chapter dedicated to DITA Open Toolkit: "Running, Configuring, and Customizing the Open Toolkit". In addition to a robust overview of DITA-OT customization and extension, the chapter contains a detailed example of customizing a PDF plug-in to specify 7" × 10" paper size and custom fonts for body text and headers.

The DITA-OT chapter in DITA for Practitioners: Volume 1 was written for DITA-OT 1.5.4, which was the latest stable version at the time it was written.

## Related concepts

Customizing PDF output on page 47

## Glossary

Certain terms have particular meaning in the context of the DITA Open Toolkit project.

## argument

Required parameter passed to the Ant process or dita command.

## DITA Open Toolkit

The open-source publishing engine for content authored in the Darwin Information Typing Architecture.

## DITA-OT

Note: Treat as a proper noun; do not precede with the definite article.

## DOST

Note: Deprecated acronym for "DITA Open Source Toolkit". Use DITA-OT instead.

## extension point

Pre-defined interface that can be added to a plug-in to allow other plug-ins to extend or customize portions of its functionality. An extendable feature is defined by declaring an

&lt;extension-point&gt; element in the plugin.xml file. Other plug-ins can then override the default behavior by defining custom code that runs when this extension point is called.

## option

Discretionary parameter passed to the Ant process or dita command.

## output format

Deliverable file or set of files containing all of the transformed content.

## parameter

Command-line argument or option passed to the Ant process or dita command.

## plug-in

Group of related files that change the default behavior of DITA-OT in some way.

## processor

Software that performs a series of operations to transform DITA content from one format to another.

## property

Ant-specific argument or option.

## template

Optional &lt;template&gt; elements can be added to plugin.xml files to define XML or XSL files that integrate DITA-OT extensions. Template files are often named with a \_template suffix, and may be used to create custom extensions, group targets, and more. Anything contained in the plug-in's template files is integrated when the plug-in is installed.

## transformation type

Component of a plug-in that defines an output format.

## transtype

Note: Abbreviated form of transformation type. Use only to refer to the transtype parameter of the dita command, or to the &lt;transtype&gt; element in a plugin.xml file that defines the output format.

## variable

Language-specific piece of generated text, most often defined in the files in org.dita.base/ xsl/common.

## XSL template

Set of rules in an XSL stylesheet that are applied to nodes that match specific XML structures.