<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="3.0"
                xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
                xmlns:xs="http://www.w3.org/2001/XMLSchema"
                xmlns:opentopic="http://www.idiominc.com/opentopic"
                xmlns:local="urn:com:bilal:dita:ai-trust:xsl"
                exclude-result-prefixes="xs opentopic local">

  <xsl:output method="text" encoding="UTF-8" indent="no"/>

  <xsl:param name="dita.ot.version" as="xs:string" select="'4.4.2'"/>
  <xsl:param name="doc.id.override" as="xs:string" select="''"/>
  <xsl:param name="schema.version" as="xs:string" select="'1.0.0'"/>

  <xsl:variable name="NL" select="'&#10;'"/>

  <!-- Collect all document-body footnotes in document order (excluding opentopic:map TOC tree) -->
  <xsl:variable name="all-footnotes" as="element()*"
                select="//*[contains(@class,' topic/fn ')][not(ancestor::opentopic:map)]"/>

  <!-- Helper: clean layout noise & collapse prose whitespace -->
  <xsl:function name="local:clean-inline" as="xs:string">
    <xsl:param name="text" as="xs:string"/>
    <xsl:variable name="no-noise" select="translate($text, '&#x00AD;&#x200B;&#xFEFF;&#13;', '')"/>
    <xsl:sequence select="replace($no-noise, '[&#9;&#10; ]+', ' ')"/>
  </xsl:function>

  <xsl:function name="local:norm-text" as="xs:string">
    <xsl:param name="text" as="xs:string"/>
    <xsl:sequence select="normalize-space(translate($text, '&#x00AD;&#x200B;&#xFEFF;', ''))"/>
  </xsl:function>

  <xsl:function name="local:yaml-escape" as="xs:string">
    <xsl:param name="val" as="xs:string"/>
    <xsl:variable name="s1" select="replace($val, '\\', '\\\\')"/>
    <xsl:variable name="s2" select="replace($s1, '&quot;', '\\&quot;')"/>
    <xsl:sequence select="local:norm-text($s2)"/>
  </xsl:function>

  <xsl:function name="local:md-hashes" as="xs:string">
    <xsl:param name="level" as="xs:integer"/>
    <xsl:variable name="clamped" select="if ($level lt 1) then 1 else if ($level gt 6) then 6 else $level"/>
    <xsl:sequence select="string-join(for $i in 1 to $clamped return '#', '')"/>
  </xsl:function>

  <xsl:function name="local:fn-number" as="xs:integer">
    <xsl:param name="fnNode" as="element()"/>
    <xsl:variable name="gid" select="generate-id($fnNode)"/>
    <xsl:variable name="idx" select="(for $i in 1 to count($all-footnotes) return if (generate-id($all-footnotes[$i]) eq $gid) then $i else ())[1]"/>
    <xsl:sequence select="if (exists($idx)) then $idx else 1"/>
  </xsl:function>

  <xsl:function name="local:element-id" as="xs:string">
    <xsl:param name="el" as="element()"/>
    <xsl:variable name="raw" select="string(($el/@oid, $el/@id, generate-id($el))[1])"/>
    <xsl:sequence select="if (contains($raw, '_Connect_42_')) then substring-after($raw, '_Connect_42_') else $raw"/>
  </xsl:function>

  <!-- Expand CALS table rows (supporting namest/nameend and morerows) into normalized grid -->
  <xsl:function name="local:expand-cals-rows" as="element()*">
    <xsl:param name="rows" as="element()*"/>
    <xsl:param name="colspecs" as="element()*"/>
    <xsl:param name="numCols" as="xs:integer"/>
    <xsl:param name="activeSpans" as="element()*"/>
    <xsl:if test="exists($rows)">
      <xsl:variable name="row" select="$rows[1]"/>
      <xsl:variable name="placed" as="element()">
        <xsl:call-template name="local:place-cals-entries">
          <xsl:with-param name="entries" select="$row/*[contains(@class,' topic/entry ')]"/>
          <xsl:with-param name="colspecs" select="$colspecs"/>
          <xsl:with-param name="numCols" select="$numCols"/>
          <xsl:with-param name="cursor" select="1"/>
          <xsl:with-param name="activeSpans" select="$activeSpans"/>
          <xsl:with-param name="cellsAcc" select="()"/>
          <xsl:with-param name="nextSpansAcc" select="()"/>
        </xsl:call-template>
      </xsl:variable>
      <row>
        <xsl:for-each select="1 to $numCols">
          <xsl:variable name="c" select="."/>
          <xsl:variable name="cell" select="$placed/cell[@col = $c][1]"/>
          <cell col="{$c}">
            <xsl:value-of select="if (exists($cell)) then string($cell) else ''"/>
          </cell>
        </xsl:for-each>
      </row>
      <xsl:sequence select="local:expand-cals-rows(subsequence($rows, 2), $colspecs, $numCols, $placed/span)"/>
    </xsl:if>
  </xsl:function>

  <xsl:function name="local:col-index" as="xs:integer">
    <xsl:param name="colname" as="xs:string?"/>
    <xsl:param name="colspecs" as="element()*"/>
    <xsl:param name="fallback" as="xs:integer"/>
    <xsl:choose>
      <xsl:when test="empty($colname) or $colname eq ''">
        <xsl:sequence select="$fallback"/>
      </xsl:when>
      <xsl:otherwise>
        <xsl:variable name="idx" select="(for $i in 1 to count($colspecs) return if ($colspecs[$i]/@colname eq $colname) then $i else ())[1]"/>
        <xsl:sequence select="if (exists($idx)) then $idx else $fallback"/>
      </xsl:otherwise>
    </xsl:choose>
  </xsl:function>

  <xsl:template name="local:place-cals-entries">
    <xsl:param name="entries" as="element()*"/>
    <xsl:param name="colspecs" as="element()*"/>
    <xsl:param name="numCols" as="xs:integer"/>
    <xsl:param name="cursor" as="xs:integer"/>
    <xsl:param name="activeSpans" as="element()*"/>
    <xsl:param name="cellsAcc" as="element()*"/>
    <xsl:param name="nextSpansAcc" as="element()*"/>

    <xsl:choose>
      <!-- First check if current cursor column is occupied by an active morerows span -->
      <xsl:when test="$cursor le $numCols and exists($activeSpans[@col = $cursor])">
        <xsl:variable name="sp" select="$activeSpans[@col = $cursor][1]"/>
        <xsl:variable name="rem" select="xs:integer($sp/@rem) - 1"/>
        <xsl:variable name="newCell" as="element()">
          <cell col="{$cursor}"><xsl:value-of select="$sp/@text"/></cell>
        </xsl:variable>
        <xsl:variable name="carried" as="element()?">
          <xsl:if test="$rem gt 0">
            <span col="{$cursor}" rem="{$rem}" text="{$sp/@text}"/>
          </xsl:if>
        </xsl:variable>
        <xsl:call-template name="local:place-cals-entries">
          <xsl:with-param name="entries" select="$entries"/>
          <xsl:with-param name="colspecs" select="$colspecs"/>
          <xsl:with-param name="numCols" select="$numCols"/>
          <xsl:with-param name="cursor" select="$cursor + 1"/>
          <xsl:with-param name="activeSpans" select="$activeSpans"/>
          <xsl:with-param name="cellsAcc" select="($cellsAcc, $newCell)"/>
          <xsl:with-param name="nextSpansAcc" select="($nextSpansAcc, $carried)"/>
        </xsl:call-template>
      </xsl:when>

      <xsl:when test="exists($entries) and $cursor le $numCols">
        <xsl:variable name="entry" select="$entries[1]"/>
        <xsl:variable name="explicitStart" select="if ($entry/@namest) then local:col-index($entry/@namest, $colspecs, $cursor) else if ($entry/@colname) then local:col-index($entry/@colname, $colspecs, $cursor) else $cursor"/>
        <xsl:variable name="startCol" select="if ($explicitStart gt $cursor) then $explicitStart else $cursor"/>
        <xsl:variable name="endCol" select="if ($entry/@nameend) then local:col-index($entry/@nameend, $colspecs, $startCol) else $startCol"/>
        <xsl:variable name="morerows" select="if ($entry/@morerows) then xs:integer($entry/@morerows) else 0"/>

        <xsl:variable name="rawText">
          <xsl:apply-templates select="$entry/node()" mode="inline"/>
        </xsl:variable>
        <xsl:variable name="cellText" select="replace(local:norm-text(string($rawText)), '\|', '\\|')"/>

        <xsl:variable name="newCells" as="element()*">
          <xsl:for-each select="$startCol to $endCol">
            <cell col="{.}">
              <xsl:value-of select="$cellText"/>
            </cell>
          </xsl:for-each>
        </xsl:variable>
        <xsl:variable name="newSpans" as="element()*">
          <xsl:if test="$morerows gt 0">
            <xsl:for-each select="$startCol to $endCol">
              <span col="{.}" rem="{$morerows}" text="{$cellText}"/>
            </xsl:for-each>
          </xsl:if>
        </xsl:variable>

        <xsl:call-template name="local:place-cals-entries">
          <xsl:with-param name="entries" select="subsequence($entries, 2)"/>
          <xsl:with-param name="colspecs" select="$colspecs"/>
          <xsl:with-param name="numCols" select="$numCols"/>
          <xsl:with-param name="cursor" select="$endCol + 1"/>
          <xsl:with-param name="activeSpans" select="$activeSpans"/>
          <xsl:with-param name="cellsAcc" select="($cellsAcc, $newCells)"/>
          <xsl:with-param name="nextSpansAcc" select="($nextSpansAcc, $newSpans)"/>
        </xsl:call-template>
      </xsl:when>

      <xsl:otherwise>
        <placed>
          <xsl:sequence select="$cellsAcc"/>
          <xsl:sequence select="$nextSpansAcc"/>
        </placed>
      </xsl:otherwise>
    </xsl:choose>
  </xsl:template>

  <!-- Root entry point -->
  <xsl:template match="/">
    <xsl:variable name="root" select="/*"/>
    <xsl:variable name="rawDocId" select="if ($doc.id.override ne '') then $doc.id.override else string(($root/@oid, $root/@id, 'document')[1])"/>
    <xsl:variable name="docId" select="if ($root/@id and string($root/@id) ne '') then local:element-id($root) else $rawDocId"/>
    <xsl:variable name="docTitle" select="local:norm-text(string((
      $root/*[contains(@class,' topic/title ')],
      $root/opentopic:map/*[contains(@class,' topic/title ')],
      $root/@title,
      $root//*[contains(@class,' topic/topic ')][1]/*[contains(@class,' topic/title ')],
      $docId
    )[1]))"/>

    <xsl:variable name="bodyOut">
      <xsl:value-of select="concat('# ', $docTitle, $NL, $NL)"/>
      <xsl:choose>
        <xsl:when test="$root[contains(@class,' map/map ')]">
          <xsl:apply-templates select="$root/*[contains(@class,' topic/topic ')]">
            <xsl:with-param name="depth" select="2" tunnel="yes"/>
          </xsl:apply-templates>
        </xsl:when>
        <xsl:when test="$root[contains(@class,' topic/topic ')]">
          <xsl:apply-templates select="$root">
            <xsl:with-param name="depth" select="2" tunnel="yes"/>
          </xsl:apply-templates>
        </xsl:when>
        <xsl:otherwise>
          <xsl:apply-templates select="$root//*[contains(@class,' topic/topic ')]">
            <xsl:with-param name="depth" select="2" tunnel="yes"/>
          </xsl:apply-templates>
        </xsl:otherwise>
      </xsl:choose>

      <xsl:if test="exists($all-footnotes)">
        <xsl:value-of select="concat($NL, '## Footnotes', $NL, $NL)"/>
        <xsl:for-each select="$all-footnotes">
          <xsl:variable name="num" select="position()"/>
          <xsl:variable name="fnText">
            <xsl:apply-templates select="node()" mode="inline"/>
          </xsl:variable>
          <xsl:value-of select="concat('[^', $num, ']: ', local:norm-text(string($fnText)), $NL)"/>
        </xsl:for-each>
      </xsl:if>
    </xsl:variable>

    <!-- Frontmatter -->
    <xsl:text>---&#10;</xsl:text>
    <xsl:value-of select="concat('schema_version: &quot;', local:yaml-escape($schema.version), '&quot;', $NL)"/>
    <xsl:value-of select="concat('doc_id: &quot;', local:yaml-escape($docId), '&quot;', $NL)"/>
    <xsl:value-of select="concat('title: &quot;', local:yaml-escape($docTitle), '&quot;', $NL)"/>
    <xsl:value-of select="concat('dita_ot_version: &quot;', local:yaml-escape($dita.ot.version), '&quot;', $NL)"/>
    <xsl:text>---&#10;</xsl:text>

    <!-- Collapse redundant blank lines outside fenced code blocks and strip trailing spaces -->
    <xsl:variable name="noTrailing" select="replace(string($bodyOut), '[ &#9;]+&#10;', '&#10;')"/>
    <xsl:variable name="normalizedBody">
      <xsl:analyze-string select="$noTrailing" regex="```[^\n]*\n[\s\S]*?\n```">
        <xsl:matching-substring>
          <xsl:value-of select="."/>
        </xsl:matching-substring>
        <xsl:non-matching-substring>
          <xsl:value-of select="replace(., '&#10;{2,}', '&#10;')"/>
        </xsl:non-matching-substring>
      </xsl:analyze-string>
    </xsl:variable>
    <xsl:value-of select="concat(replace(string($normalizedBody), '^\s+|\s+$', ''), $NL)"/>
  </xsl:template>

  <!-- Suppress navigation/metadata/noise blocks -->
  <xsl:template match="opentopic:map | *[contains(@class,' topic/prolog ')] | *[contains(@class,' map/topicmeta ')] | *[contains(@class,' topic/related-links ')] | *[contains(@class,' topic/indexterm ')] | *[contains(@class,' topic/indextermref ')] | *[contains(@class,' topic/draft-comment ')] | processing-instruction() | comment()"/>

  <!-- Topics -->
  <xsl:template match="*[contains(@class,' topic/topic ')]">
    <xsl:param name="depth" as="xs:integer" select="2" tunnel="yes"/>
    <xsl:variable name="tTitle" select="local:norm-text(string(*[contains(@class,' topic/title ')][1]))"/>
    <xsl:if test="$tTitle ne ''">
      <xsl:value-of select="concat(local:md-hashes($depth), ' ', $tTitle, $NL, $NL)"/>
    </xsl:if>
    <xsl:apply-templates select="*[contains(@class,' topic/shortdesc ')] | *[contains(@class,' topic/abstract ')] | *[contains(@class,' topic/body ')] | *[contains(@class,' topic/topic ')]">
      <xsl:with-param name="depth" select="$depth + 1" tunnel="yes"/>
    </xsl:apply-templates>
  </xsl:template>

  <!-- Abstract (including glossdef) -->
  <xsl:template match="*[contains(@class,' topic/abstract ')]">
    <xsl:choose>
      <xsl:when test="exists(*[contains(@class,' topic/p ') or contains(@class,' topic/ul ') or contains(@class,' topic/ol ') or contains(@class,' topic/dl ') or contains(@class,' topic/shortdesc ') or contains(@class,' topic/simpletable ') or contains(@class,' topic/table ')])">
        <xsl:apply-templates select="node()"/>
      </xsl:when>
      <xsl:otherwise>
        <xsl:variable name="txt">
          <xsl:apply-templates select="node()" mode="inline"/>
        </xsl:variable>
        <xsl:variable name="clean" select="local:norm-text(string($txt))"/>
        <xsl:if test="$clean ne ''">
          <xsl:value-of select="concat($clean, $NL, $NL)"/>
        </xsl:if>
      </xsl:otherwise>
    </xsl:choose>
  </xsl:template>

  <!-- Shortdesc -->
  <xsl:template match="*[contains(@class,' topic/shortdesc ')]">
    <xsl:variable name="txt">
      <xsl:apply-templates select="node()" mode="inline"/>
    </xsl:variable>
    <xsl:variable name="clean" select="local:norm-text(string($txt))"/>
    <xsl:if test="$clean ne ''">
      <xsl:value-of select="concat('*', $clean, '*', $NL, $NL)"/>
    </xsl:if>
  </xsl:template>

  <!-- Body -->
  <xsl:template match="*[contains(@class,' topic/body ')]">
    <xsl:apply-templates select="node()"/>
  </xsl:template>

  <!-- Sections & Examples -->
  <xsl:template match="*[contains(@class,' topic/section ')] | *[contains(@class,' topic/example ')]">
    <xsl:param name="depth" as="xs:integer" select="3" tunnel="yes"/>
    <xsl:variable name="sTitle" select="local:norm-text(string(*[contains(@class,' topic/title ')][1]))"/>
    <xsl:if test="$sTitle ne ''">
      <xsl:value-of select="concat(local:md-hashes($depth), ' ', $sTitle, $NL, $NL)"/>
    </xsl:if>
    <xsl:apply-templates select="node()[not(self::*[contains(@class,' topic/title ')])]"/>
  </xsl:template>

  <!-- Paragraphs -->
  <xsl:template match="*[contains(@class,' topic/p ')]">
    <xsl:variable name="txt">
      <xsl:apply-templates select="node()" mode="inline"/>
    </xsl:variable>
    <xsl:variable name="clean" select="local:norm-text(string($txt))"/>
    <xsl:if test="$clean ne ''">
      <xsl:value-of select="concat($clean, $NL, $NL)"/>
    </xsl:if>
  </xsl:template>

  <!-- Callouts / Notes -->
  <xsl:template match="*[contains(@class,' topic/note ')]">
    <xsl:variable name="kind" select="upper-case(if (@type) then string(@type) else 'note')"/>
    <xsl:variable name="txt">
      <xsl:apply-templates select="node()" mode="inline"/>
    </xsl:variable>
    <xsl:variable name="clean" select="local:norm-text(string($txt))"/>
    <xsl:if test="$clean ne ''">
      <xsl:value-of select="concat('&gt; **[', $kind, ']** ', $clean, $NL, $NL)"/>
    </xsl:if>
  </xsl:template>

  <!-- Bound Figures: ![caption](fig-id) -->
  <xsl:template match="*[contains(@class,' topic/fig ')]">
    <xsl:variable name="figId" select="local:element-id(.)"/>
    <xsl:variable name="titleRaw" select="local:norm-text(string(*[contains(@class,' topic/title ')][1]))"/>
    <xsl:variable name="altRaw" select="local:norm-text(string(.//*[contains(@class,' topic/alt ')][1]))"/>
    <xsl:variable name="caption" select="if ($titleRaw ne '') then $titleRaw else if ($altRaw ne '') then $altRaw else $figId"/>
    <xsl:value-of select="concat('![', $caption, '](', $figId, ')', $NL, $NL)"/>
  </xsl:template>

  <!-- Typed Fenced Code Blocks -->
  <xsl:template match="*[contains(@class,' pr-d/codeblock ')] | *[contains(@class,' topic/pre ')]">
    <xsl:variable name="rawLang" select="normalize-space(string(@outputclass))"/>
    <xsl:variable name="lang" select="if (starts-with($rawLang, 'language-')) then substring-after($rawLang, 'language-') else tokenize($rawLang, '\s+')[1]"/>
    <xsl:variable name="rawCode" select="translate(string(.), '&#x00AD;&#x200B;&#13;', '')"/>
    <xsl:variable name="trimmedCode" select="replace(replace($rawCode, '^&#10;+', ''), '&#10;+$', '')"/>
    <xsl:value-of select="concat('```', $lang, $NL, $trimmedCode, $NL, '```', $NL, $NL)"/>
  </xsl:template>

  <!-- Lists (ordered & unordered with nested list support) -->
  <xsl:template match="*[contains(@class,' topic/ul ')] | *[contains(@class,' topic/ol ')]">
    <xsl:param name="listDepth" as="xs:integer" select="0" tunnel="yes"/>
    <xsl:variable name="isOrdered" select="contains(@class, ' topic/ol ')"/>
    <xsl:for-each select="*[contains(@class,' topic/li ')]">
      <xsl:variable name="indent" select="string-join(for $i in 1 to ($listDepth * 2) return ' ', '')"/>
      <xsl:variable name="marker" select="if ($isOrdered) then concat(position(), '. ') else '- '"/>
      <xsl:variable name="liInline">
        <xsl:apply-templates select="node()[not(self::*[contains(@class,' topic/ul ') or contains(@class,' topic/ol ')])]" mode="inline"/>
      </xsl:variable>
      <xsl:value-of select="concat($indent, $marker, local:norm-text(string($liInline)), $NL)"/>
      <xsl:apply-templates select="*[contains(@class,' topic/ul ') or contains(@class,' topic/ol ')]">
        <xsl:with-param name="listDepth" select="$listDepth + 1" tunnel="yes"/>
      </xsl:apply-templates>
    </xsl:for-each>
    <xsl:if test="$listDepth eq 0">
      <xsl:value-of select="$NL"/>
    </xsl:if>
  </xsl:template>

  <!-- Definition lists & parameter lists (<dl>/<dlentry>/<dt>/<dd>, <parml>/<plentry>/<pt>/<pd>) -->
  <xsl:template match="*[contains(@class,' topic/dl ')]">
    <xsl:apply-templates select="*[contains(@class,' topic/dlentry ')]"/>
    <xsl:value-of select="$NL"/>
  </xsl:template>

  <xsl:template match="*[contains(@class,' topic/dlentry ')]">
    <xsl:variable name="dtText">
      <xsl:apply-templates select="*[contains(@class,' topic/dt ')]/node()" mode="inline"/>
    </xsl:variable>
    <xsl:variable name="ddParts" as="xs:string*">
      <xsl:for-each select="*[contains(@class,' topic/dd ')]">
        <xsl:variable name="ddIn">
          <xsl:apply-templates select="node()" mode="inline"/>
        </xsl:variable>
        <xsl:variable name="ddNorm" select="local:norm-text(string($ddIn))"/>
        <xsl:if test="$ddNorm ne ''">
          <xsl:sequence select="$ddNorm"/>
        </xsl:if>
      </xsl:for-each>
    </xsl:variable>
    <xsl:value-of select="concat('- **', local:norm-text(string($dtText)), '**: ', string-join($ddParts, '; '), $NL)"/>
  </xsl:template>

  <!-- CALS Tables -> GFM Pipe Tables -->
  <xsl:template match="*[contains(@class,' topic/table ')]">
    <xsl:variable name="tTitle" select="local:norm-text(string(*[contains(@class,' topic/title ')][1]))"/>
    <xsl:if test="$tTitle ne ''">
      <xsl:value-of select="concat('**', $tTitle, '**', $NL, $NL)"/>
    </xsl:if>
    <xsl:apply-templates select="*[contains(@class,' topic/tgroup ')]"/>
  </xsl:template>

  <xsl:template match="*[contains(@class,' topic/tgroup ')]">
    <xsl:variable name="colspecs" select="*[contains(@class,' topic/colspec ')]"/>
    <xsl:variable name="numCols" select="if (@cols) then xs:integer(@cols) else if (exists($colspecs)) then count($colspecs) else max((for $r in .//*[contains(@class,' topic/row ')] return count($r/*[contains(@class,' topic/entry ')]), 1))"/>

    <xsl:variable name="theadRows" select="*[contains(@class,' topic/thead ')]/*[contains(@class,' topic/row ')]"/>
    <xsl:variable name="tbodyRows" select="*[contains(@class,' topic/tbody ')]/*[contains(@class,' topic/row ')]"/>

    <!-- Expand thead grid and flatten multi-row headers deterministically -->
    <xsl:variable name="headGrid" select="local:expand-cals-rows($theadRows, $colspecs, $numCols, ())"/>
    <xsl:variable name="headerCells" as="xs:string*">
      <xsl:choose>
        <xsl:when test="exists($headGrid)">
          <xsl:for-each select="1 to $numCols">
            <xsl:variable name="c" select="."/>
            <xsl:variable name="vals" select="for $r in $headGrid return string($r/cell[@col = $c][1])"/>
            <xsl:variable name="deduped" as="xs:string*">
              <xsl:for-each select="1 to count($vals)">
                <xsl:variable name="idx" select="."/>
                <xsl:variable name="v" select="normalize-space($vals[$idx])"/>
                <xsl:if test="$v ne '' and ($idx eq 1 or $v ne normalize-space($vals[$idx - 1]))">
                  <xsl:sequence select="$v"/>
                </xsl:if>
              </xsl:for-each>
            </xsl:variable>
            <xsl:sequence select="if (exists($deduped)) then string-join($deduped, ': ') else concat('Col ', $c)"/>
          </xsl:for-each>
        </xsl:when>
        <xsl:otherwise>
          <xsl:for-each select="1 to $numCols">
            <xsl:sequence select="concat('Col ', .)"/>
          </xsl:for-each>
        </xsl:otherwise>
      </xsl:choose>
    </xsl:variable>

    <xsl:value-of select="concat('|', string-join($headerCells, '|'), '|', $NL)"/>
    <xsl:value-of select="concat('|', string-join(for $c in 1 to $numCols return '-', '|'), '|', $NL)"/>

    <!-- Expand tbody grid -->
    <xsl:variable name="bodyGrid" select="local:expand-cals-rows($tbodyRows, $colspecs, $numCols, ())"/>
    <xsl:for-each select="$bodyGrid">
      <xsl:variable name="r" select="."/>
      <xsl:variable name="cells" select="for $c in 1 to $numCols return string($r/cell[@col = $c][1])"/>
      <xsl:value-of select="concat('|', string-join($cells, '|'), '|', $NL)"/>
    </xsl:for-each>
    <xsl:value-of select="$NL"/>
  </xsl:template>

  <!-- Simpletable -> GFM Pipe Table -->
  <xsl:template match="*[contains(@class,' topic/simpletable ')]">
    <xsl:variable name="headRow" select="*[contains(@class,' topic/sthead ')]"/>
    <xsl:variable name="bodyRows" select="*[contains(@class,' topic/strow ')]"/>
    <xsl:variable name="numCols" select="max((count($headRow/*), for $r in $bodyRows return count($r/*), 1))"/>
    <xsl:variable name="headCells" as="xs:string*">
      <xsl:for-each select="1 to $numCols">
        <xsl:variable name="c" select="."/>
        <xsl:variable name="txt">
          <xsl:apply-templates select="$headRow/*[$c]/node()" mode="inline"/>
        </xsl:variable>
        <xsl:variable name="clean" select="replace(local:norm-text(string($txt)), '\|', '\\|')"/>
        <xsl:sequence select="if ($clean ne '') then $clean else concat('Col ', $c)"/>
      </xsl:for-each>
    </xsl:variable>
    <xsl:value-of select="concat('|', string-join($headCells, '|'), '|', $NL)"/>
    <xsl:value-of select="concat('|', string-join(for $c in 1 to $numCols return '-', '|'), '|', $NL)"/>
    <xsl:for-each select="$bodyRows">
      <xsl:variable name="r" select="."/>
      <xsl:variable name="cells" as="xs:string*">
        <xsl:for-each select="1 to $numCols">
          <xsl:variable name="c" select="."/>
          <xsl:variable name="txt">
            <xsl:apply-templates select="$r/*[$c]/node()" mode="inline"/>
          </xsl:variable>
          <xsl:sequence select="replace(local:norm-text(string($txt)), '\|', '\\|')"/>
        </xsl:for-each>
      </xsl:variable>
      <xsl:value-of select="concat('|', string-join($cells, '|'), '|', $NL)"/>
    </xsl:for-each>
    <xsl:value-of select="$NL"/>
  </xsl:template>

  <!-- Inline mode formatting -->
  <xsl:template match="text()" mode="inline">
    <xsl:value-of select="local:clean-inline(.)"/>
  </xsl:template>

  <xsl:template match="*[contains(@class,' topic/p ') or contains(@class,' topic/div ')]" mode="inline">
    <xsl:text> </xsl:text>
    <xsl:apply-templates select="node()" mode="inline"/>
    <xsl:text> </xsl:text>
  </xsl:template>

  <xsl:template match="*[contains(@class,' topic/note ')]" mode="inline">
    <xsl:variable name="kind" select="upper-case(if (@type) then string(@type) else 'note')"/>
    <xsl:text>[</xsl:text><xsl:value-of select="$kind"/><xsl:text>] </xsl:text>
    <xsl:apply-templates select="node()" mode="inline"/>
  </xsl:template>

  <xsl:template match="*[contains(@class,' hi-d/b ')]" mode="inline">
    <xsl:text>**</xsl:text>
    <xsl:apply-templates select="node()" mode="inline"/>
    <xsl:text>**</xsl:text>
  </xsl:template>

  <xsl:template match="*[contains(@class,' hi-d/i ')]" mode="inline">
    <xsl:text>*</xsl:text>
    <xsl:apply-templates select="node()" mode="inline"/>
    <xsl:text>*</xsl:text>
  </xsl:template>

  <xsl:template match="*[contains(@class,' pr-d/codeph ')] | *[contains(@class,' sw-d/filepath ')] | *[contains(@class,' sw-d/cmdname ')] | *[contains(@class,' pr-d/parmname ')] | *[contains(@class,' sw-d/varname ')] | *[contains(@class,' hi-d/tt ')]" mode="inline">
    <xsl:text>`</xsl:text>
    <xsl:value-of select="local:norm-text(string(.))"/>
    <xsl:text>`</xsl:text>
  </xsl:template>

  <!-- Inline Footnotes -->
  <xsl:template match="*[contains(@class,' topic/fn ')]" mode="inline">
    <xsl:value-of select="concat('[^', local:fn-number(.), ']')"/>
  </xsl:template>

  <!-- Cross-references (resolve footnotes & figures/sections cleanly) -->
  <xsl:template match="*[contains(@class,' topic/indexterm ')] | *[contains(@class,' topic/indextermref ')] | *[contains(@class,' topic/draft-comment ')]" mode="inline"/>
  <xsl:template match="*[contains(@class,' topic/xref ')]/*[contains(@class,' topic/desc ')]" mode="inline"/>
  <xsl:template match="*[contains(@class,' topic/xref ')]" mode="inline">
    <xsl:variable name="href" select="string(@href)"/>
    <xsl:variable name="rawFrag" select="tokenize($href, '[#/]')[last()]"/>
    <xsl:variable name="frag" select="if (contains($rawFrag, '_Connect_42_')) then substring-after($rawFrag, '_Connect_42_') else $rawFrag"/>
    <xsl:choose>
      <xsl:when test="@type eq 'fn' or exists($all-footnotes[local:element-id(.) eq $frag])">
        <xsl:variable name="targetFn" select="$all-footnotes[local:element-id(.) eq $frag][1]"/>
        <xsl:choose>
          <xsl:when test="exists($targetFn)">
            <xsl:value-of select="concat('[^', local:fn-number($targetFn), ']')"/>
          </xsl:when>
          <xsl:otherwise>
            <xsl:apply-templates select="node()" mode="inline"/>
          </xsl:otherwise>
        </xsl:choose>
      </xsl:when>
      <xsl:otherwise>
        <xsl:variable name="inner">
          <xsl:apply-templates select="node()" mode="inline"/>
        </xsl:variable>
        <xsl:variable name="cleanInner" select="local:norm-text(string($inner))"/>
        <xsl:choose>
          <xsl:when test="$cleanInner ne ''">
            <xsl:value-of select="$cleanInner"/>
          </xsl:when>
          <xsl:otherwise>
            <xsl:variable name="target" select="(//*[not(ancestor::opentopic:map)][local:element-id(.) eq $frag])[1]"/>
            <xsl:variable name="targetTitle" select="local:norm-text(string($target/*[contains(@class,' topic/title ')][1]))"/>
            <xsl:value-of select="if ($targetTitle ne '') then $targetTitle else $frag"/>
          </xsl:otherwise>
        </xsl:choose>
      </xsl:otherwise>
    </xsl:choose>
  </xsl:template>

  <!-- Fallback inline -->
  <xsl:template match="*" mode="inline">
    <xsl:apply-templates select="node()" mode="inline"/>
  </xsl:template>

  <!-- Fallback block -->
  <xsl:template match="*">
    <xsl:apply-templates select="node()"/>
  </xsl:template>
  <xsl:template match="text()"/>

</xsl:stylesheet>
