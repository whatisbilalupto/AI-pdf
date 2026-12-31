package com.bilal.dita.aitrust;

import org.apache.pdfbox.Loader;
import org.apache.pdfbox.cos.COSArray;
import org.apache.pdfbox.cos.COSBase;
import org.apache.pdfbox.cos.COSFloat;
import org.apache.pdfbox.cos.COSInteger;
import org.apache.pdfbox.cos.COSName;
import org.apache.pdfbox.cos.COSNumber;
import org.apache.pdfbox.cos.COSObject;
import org.apache.pdfbox.pdmodel.PDDocument;
import org.apache.pdfbox.pdmodel.PDDocumentCatalog;
import org.apache.pdfbox.pdmodel.PDDocumentNameDictionary;
import org.apache.pdfbox.pdmodel.PDEmbeddedFilesNameTreeNode;
import org.apache.pdfbox.pdmodel.PDPage;
import org.apache.pdfbox.pdmodel.PDResources;
import org.apache.pdfbox.pdmodel.common.PDMetadata;
import org.apache.pdfbox.pdmodel.common.filespecification.PDComplexFileSpecification;
import org.apache.pdfbox.pdmodel.common.filespecification.PDEmbeddedFile;
import org.apache.pdfbox.pdmodel.graphics.PDXObject;
import org.apache.pdfbox.pdmodel.graphics.form.PDFormXObject;
import org.apache.pdfbox.pdmodel.interactive.annotation.PDAnnotation;
import org.apache.pdfbox.text.PDFTextStripper;
import org.apache.xmpbox.XMPMetadata;
import org.apache.xmpbox.schema.DublinCoreSchema;
import org.apache.xmpbox.schema.PDFAIdentificationSchema;
import org.apache.xmpbox.schema.XMPBasicSchema;
import org.apache.xmpbox.xml.XmpSerializer;
import org.bouncycastle.asn1.ASN1ObjectIdentifier;
import org.bouncycastle.asn1.DEROctetString;
import org.bouncycastle.asn1.DERTaggedObject;
import org.bouncycastle.asn1.pkcs.PrivateKeyInfo;
import org.bouncycastle.asn1.x509.AlgorithmIdentifier;
import org.bouncycastle.crypto.params.Ed25519PrivateKeyParameters;
import org.bouncycastle.crypto.params.Ed25519PublicKeyParameters;
import org.bouncycastle.crypto.signers.Ed25519Signer;
import org.bouncycastle.crypto.util.PrivateKeyFactory;
import org.bouncycastle.crypto.util.PrivateKeyInfoFactory;
import org.bouncycastle.crypto.util.SubjectPublicKeyInfoFactory;
import org.bouncycastle.jce.provider.BouncyCastleProvider;
import org.bouncycastle.pqc.crypto.mldsa.MLDSAParameters;
import org.bouncycastle.pqc.crypto.mldsa.MLDSAPrivateKeyParameters;
import org.bouncycastle.pqc.crypto.mldsa.MLDSAPublicKeyParameters;
import org.bouncycastle.pqc.crypto.mldsa.MLDSASigner;
import org.bouncycastle.util.io.pem.PemObject;
import org.bouncycastle.util.io.pem.PemReader;
import org.bouncycastle.util.io.pem.PemWriter;

import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.OutputStream;
import java.io.PrintStream;
import java.io.StringReader;
import java.io.StringWriter;
import java.math.BigDecimal;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.nio.file.StandardCopyOption;
import java.security.MessageDigest;
import java.security.SecureRandom;
import java.security.Security;
import java.text.Normalizer;
import java.time.Instant;
import java.time.ZoneOffset;
import java.time.format.DateTimeFormatter;
import java.time.temporal.ChronoUnit;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Base64;
import java.util.Calendar;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.TimeZone;
import java.util.TreeMap;

/**
 * PDF/A-3 Associated Files (/AF) embedder for DITA-OT pdf-ai-trust.
 * Computes whole-PDF byte-stream sealing (excluding only integrity-record.json
 * and integrity-record.sig raw streams), canonicalizes JSON per RFC 8785 (JCS),
 * signs with FIPS 204 ML-DSA-65 by default (also supporting ML-DSA-44, ML-DSA-87,
 * and deprecated legacy Ed25519), sanitizes indirect BBox references for strict
 * veraPDF PDF/A-3b compliance, and embeds all four layers inside the PDF Catalog.
 */
public final class PdfAiTrustEmbedder {

    private static final String SCHEMA_VERSION = "1.0.0";
    private static final String CANONICAL_FORMAT = "text/markdown; variant=canonical-dita-v1";
    private static final String SEALING_MODE = "whole-pdf-byterange-v1";
    private static final String VISIBLE_CANONICALIZER = "pdfbox-3.0.8:sort=true:nfkc:ws-collapse";
    private static final String DEFAULT_SIGNATURE_ALGORITHM = "ML-DSA-65";
    private static final String ZERO_HEX_64 = "0".repeat(64);
    private static final Map<String, Integer> SIGNATURE_LENGTHS = Map.of(
            "ML-DSA-44", 2420,
            "ML-DSA-65", 3309,
            "ML-DSA-87", 4627,
            "Ed25519", 64
    );
    // NIST FIPS 204 / RFC 9881 OIDs for ML-DSA parameter sets
    private static final Map<String, ASN1ObjectIdentifier> MLDSA_OIDS = Map.of(
            "ML-DSA-44", new ASN1ObjectIdentifier("2.16.840.1.101.3.4.3.17"),
            "ML-DSA-65", new ASN1ObjectIdentifier("2.16.840.1.101.3.4.3.18"),
            "ML-DSA-87", new ASN1ObjectIdentifier("2.16.840.1.101.3.4.3.19")
    );
    private static final Map<String, MLDSAParameters> MLDSA_PARAMS = Map.of(
            "ML-DSA-44", MLDSAParameters.ml_dsa_44,
            "ML-DSA-65", MLDSAParameters.ml_dsa_65,
            "ML-DSA-87", MLDSAParameters.ml_dsa_87
    );

    static {
        if (Security.getProvider(BouncyCastleProvider.PROVIDER_NAME) == null) {
            Security.addProvider(new BouncyCastleProvider());
        }
    }

    private PdfAiTrustEmbedder() {
    }

    private static byte[] buildSigPlaceholder(String algorithm) {
        Integer expectedLen = SIGNATURE_LENGTHS.get(algorithm);
        if (expectedLen == null) {
            throw new IllegalArgumentException("Unsupported signature algorithm: " + algorithm);
        }
        String prefix = "__PDF_AI_TRUST_" + algorithm.replace('-', '_') + "_SIG_PLACEHOLDER_V2_";
        StringBuilder sb = new StringBuilder(expectedLen);
        sb.append(prefix);
        int idx = 0;
        while (sb.length() < expectedLen) {
            sb.append((char) ('0' + (idx % 10)));
            idx++;
        }
        return sb.substring(0, expectedLen).getBytes(StandardCharsets.US_ASCII);
    }

    public static void main(String[] args) throws Exception {
        Map<String, String> opts = parseArgs(args);

        if (opts.containsKey("extract-visible")) {
            Path pdfPath = Paths.get(opts.get("extract-visible"));
            String normalized = extractNormalizedVisibleText(pdfPath);
            PrintStream utf8Out = new PrintStream(System.out, true, StandardCharsets.UTF_8);
            utf8Out.print(normalized);
            return;
        }

        if (opts.containsKey("visible-hash")) {
            Path pdfPath = Paths.get(opts.get("visible-hash"));
            String normalized = extractNormalizedVisibleText(pdfPath);
            System.out.print(sha256Hex(normalized.getBytes(StandardCharsets.UTF_8)));
            return;
        }

        Path inputPdf = Paths.get(requireOpt(opts, "input-pdf"));
        Path outputPdf = Paths.get(opts.getOrDefault("output-pdf", inputPdf.toString()));
        Path canonicalMdPath = Paths.get(requireOpt(opts, "canonical-md"));
        if (!Files.isRegularFile(inputPdf)) {
            throw new IllegalArgumentException("Input PDF not found: " + inputPdf);
        }
        if (!Files.isRegularFile(canonicalMdPath)) {
            throw new IllegalArgumentException("Canonical Markdown not found: " + canonicalMdPath);
        }

        byte[] canonicalBytes = Files.readAllBytes(canonicalMdPath);
        String canonicalText = new String(canonicalBytes, StandardCharsets.UTF_8);
        Map<String, String> fm = parseYamlFrontmatter(canonicalText);

        String docId = opts.containsKey("doc-id") && !opts.get("doc-id").isBlank()
                ? opts.get("doc-id")
                : fm.getOrDefault("doc_id", stripExtension(inputPdf.getFileName().toString()));
        String docTitle = opts.containsKey("doc-title") && !opts.get("doc-title").isBlank()
                ? opts.get("doc-title")
                : fm.getOrDefault("title", docId);
        String issuerUrl = opts.getOrDefault("issuer-url", "");
        String cliPrivateKey = opts.getOrDefault("private-key", "");
        String requestedAlg = normalizeAlgorithm(opts.getOrDefault("signature-algorithm", DEFAULT_SIGNATURE_ALGORITHM));
        Path keysDir = Paths.get(opts.getOrDefault("keys-dir", "keys"));

        String canonicalLayerSha256 = sha256Hex(canonicalBytes);
        byte[] manifestBytes = buildNegotiationManifestJcsBytes();
        String manifestSha256 = sha256Hex(manifestBytes);

        // Optional informational legacy visible-text digest if needed for audit comparison
        KeyMaterial keys = resolveSigningKeys(cliPrivateKey, keysDir, requestedAlg);
        String sigAlg = keys.algorithm;
        if ("Ed25519".equals(sigAlg)) {
            System.err.println("[pdf-ai-trust] WARNING: Ed25519 is deprecated per NIST Dec 30, 2026 PQC transition timelines "
                    + "(disallowed for new signatures after Dec 31, 2027). Migrate to ML-DSA-65 (FIPS 204).");
        }
        byte[] sigPlaceholder = buildSigPlaceholder(sigAlg);
        int expectedSigLen = SIGNATURE_LENGTHS.get(sigAlg);
        String keyId = sha256Hex(keys.publicSpkiDer);
        String generatedUtc = DateTimeFormatter.ISO_INSTANT.format(
                Instant.now().truncatedTo(ChronoUnit.SECONDS));

        byte[] placeholderRecordBytes = buildIntegrityRecordJcsBytes(
                docId,
                generatedUtc,
                ZERO_HEX_64,
                canonicalLayerSha256,
                manifestSha256,
                ZERO_HEX_64,
                keyId,
                issuerUrl,
                sigAlg
        );

        byte[] pdfBytes = renderContainerWithPlaceholders(
                inputPdf,
                docTitle,
                canonicalBytes,
                placeholderRecordBytes,
                sigPlaceholder,
                manifestBytes
        );

        int recOffset = indexOfUnique(pdfBytes, placeholderRecordBytes, "integrity-record.json placeholder");
        int sigOffset = indexOfUnique(pdfBytes, sigPlaceholder, "integrity-record.sig placeholder");

        String sealedPdfSha256 = sha256OutsideTwoRanges(
                pdfBytes,
                recOffset, placeholderRecordBytes.length,
                sigOffset, sigPlaceholder.length
        );

        String bindingInput = sealedPdfSha256 + canonicalLayerSha256 + manifestSha256;
        String wholeDocBindingSha256 = sha256Hex(bindingInput.getBytes(StandardCharsets.UTF_8));

        byte[] finalRecordBytes = buildIntegrityRecordJcsBytes(
                docId,
                generatedUtc,
                sealedPdfSha256,
                canonicalLayerSha256,
                manifestSha256,
                wholeDocBindingSha256,
                keyId,
                issuerUrl,
                sigAlg
        );
        if (finalRecordBytes.length != placeholderRecordBytes.length) {
            throw new IllegalStateException(
                    "RFC 8785 JCS integrity record length changed after sealing: "
                            + placeholderRecordBytes.length + " vs " + finalRecordBytes.length);
        }

        byte[] signatureBytes = signPayload(keys, finalRecordBytes);
        if (signatureBytes.length != expectedSigLen) {
            throw new IllegalStateException(
                    "Expected " + expectedSigLen + "-byte " + sigAlg + " signature, got " + signatureBytes.length);
        }

        System.arraycopy(finalRecordBytes, 0, pdfBytes, recOffset, finalRecordBytes.length);
        System.arraycopy(signatureBytes, 0, pdfBytes, sigOffset, signatureBytes.length);

        Path absOut = outputPdf.toAbsolutePath();
        Files.createDirectories(absOut.getParent());
        Path tempOut = Files.createTempFile(absOut.getParent(), "pdf-ai-trust-", ".pdf");
        try {
            Files.write(tempOut, pdfBytes);
            Files.move(tempOut, absOut, StandardCopyOption.REPLACE_EXISTING);
        } finally {
            Files.deleteIfExists(tempOut);
        }

        System.out.println("[pdf-ai-trust] Embedded & sealed PDF/A-3 /AF layers -> " + absOut);
        System.out.println("[pdf-ai-trust] doc_id=" + docId + " alg=" + sigAlg + " key_id=" + keyId + " mode=" + SEALING_MODE);
        System.out.println("[pdf-ai-trust] sealed_pdf_sha256=" + sealedPdfSha256);
        System.out.println("[pdf-ai-trust] canonical_layer_sha256=" + canonicalLayerSha256);
        System.out.println("[pdf-ai-trust] manifest_sha256=" + manifestSha256);
        System.out.println("[pdf-ai-trust] whole_document_binding_sha256=" + wholeDocBindingSha256);
    }

    public static String extractNormalizedVisibleText(Path pdfPath) throws IOException {
        try (PDDocument document = Loader.loadPDF(pdfPath.toFile())) {
            PDFTextStripper stripper = new PDFTextStripper();
            stripper.setSortByPosition(true);
            String raw = stripper.getText(document);
            return normalizeVisibleText(raw);
        }
    }

    public static String normalizeVisibleText(String raw) {
        if (raw == null || raw.isEmpty()) {
            return "";
        }
        String nfkc = Normalizer.normalize(raw, Normalizer.Form.NFKC);
        String cleaned = nfkc.replace("\u00AD", "").replace("\u200B", "").replace("\uFEFF", "");
        return cleaned.replaceAll("\\s+", " ").trim();
    }

    private static byte[] buildNegotiationManifestJcsBytes() {
        Map<String, Object> manifest = new LinkedHashMap<>();
        manifest.put("canonical_format", CANONICAL_FORMAT);
        manifest.put("fallback_policy", "REJECT_ON_MISMATCH");
        manifest.put("required_capabilities", List.of("gfm_tables", "bound_captions", "semantic_footnotes"));
        manifest.put("schema_version", SCHEMA_VERSION);
        manifest.put("supported_versions", List.of(SCHEMA_VERSION));
        return rfc8785Canonicalize(manifest).getBytes(StandardCharsets.UTF_8);
    }

    private static byte[] buildIntegrityRecordJcsBytes(
            String docId,
            String generatedUtc,
            String sealedPdfSha256,
            String canonicalSha,
            String manifestSha,
            String wholeDocSha,
            String keyId,
            String issuerUrl,
            String signatureAlgorithm
    ) {
        Map<String, Object> record = new LinkedHashMap<>();
        record.put("canonical_layer_sha256", canonicalSha);
        record.put("doc_id", docId);
        record.put("generated_utc", generatedUtc);
        if (issuerUrl != null && !issuerUrl.isBlank()) {
            record.put("issuer_url", issuerUrl.trim());
        }
        record.put("jcs_canonicalization", "RFC-8785");
        record.put("key_id", keyId);
        record.put("manifest_sha256", manifestSha);
        record.put("schema_version", SCHEMA_VERSION);
        record.put("sealed_pdf_sha256", sealedPdfSha256);
        record.put("sealing_mode", SEALING_MODE);
        record.put("signature_algorithm", signatureAlgorithm);
        record.put("visible_text_canonicalizer", VISIBLE_CANONICALIZER);
        record.put("whole_document_binding_sha256", wholeDocSha);
        return rfc8785Canonicalize(record).getBytes(StandardCharsets.UTF_8);
    }

    /**
     * Strict RFC 8785 JSON Canonicalization Scheme (JCS) serializer.
     * Sorts object keys by UTF-16 code units (Java String.compareTo), emits
     * compact JSON without insignificant whitespace or trailing newline, and
     * applies RFC 8785 Section 3.2.2.2 minimal string escaping.
     */
    public static String rfc8785Canonicalize(Object value) {
        StringBuilder sb = new StringBuilder();
        appendJcsValue(sb, value);
        return sb.toString();
    }

    private static void appendJcsValue(StringBuilder sb, Object value) {
        if (value == null) {
            sb.append("null");
        } else if (value instanceof Boolean) {
            sb.append(((Boolean) value) ? "true" : "false");
        } else if (value instanceof Integer || value instanceof Long) {
            sb.append(value.toString());
        } else if (value instanceof Number) {
            double d = ((Number) value).doubleValue();
            if (Double.isNaN(d) || Double.isInfinite(d)) {
                throw new IllegalArgumentException("RFC 8785 forbids NaN/Infinity numbers");
            }
            if (d == 0.0) {
                sb.append("0");
            } else if (d == Math.rint(d) && Math.abs(d) < 9e15) {
                sb.append((long) d);
            } else if (Math.abs(d) >= 1e-6 && Math.abs(d) < 1e21) {
                sb.append(BigDecimal.valueOf(d).stripTrailingZeros().toPlainString());
            } else {
                sb.append(Double.toString(d).replace('E', 'e'));
            }
        } else if (value instanceof String) {
            appendJcsString(sb, (String) value);
        } else if (value instanceof Map<?, ?>) {
            TreeMap<String, Object> sorted = new TreeMap<>();
            for (Map.Entry<?, ?> entry : ((Map<?, ?>) value).entrySet()) {
                sorted.put(String.valueOf(entry.getKey()), entry.getValue());
            }
            sb.append('{');
            boolean first = true;
            for (Map.Entry<String, Object> entry : sorted.entrySet()) {
                if (!first) {
                    sb.append(',');
                }
                first = false;
                appendJcsString(sb, entry.getKey());
                sb.append(':');
                appendJcsValue(sb, entry.getValue());
            }
            sb.append('}');
        } else if (value instanceof List<?>) {
            sb.append('[');
            boolean first = true;
            for (Object item : (List<?>) value) {
                if (!first) {
                    sb.append(',');
                }
                first = false;
                appendJcsValue(sb, item);
            }
            sb.append(']');
        } else {
            appendJcsString(sb, String.valueOf(value));
        }
    }

    private static void appendJcsString(StringBuilder sb, String s) {
        sb.append('"');
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            switch (ch) {
                case '"' -> sb.append("\\\"");
                case '\\' -> sb.append("\\\\");
                case '\b' -> sb.append("\\b");
                case '\f' -> sb.append("\\f");
                case '\n' -> sb.append("\\n");
                case '\r' -> sb.append("\\r");
                case '\t' -> sb.append("\\t");
                default -> {
                    if (ch < 0x20) {
                        sb.append(String.format("\\u%04x", (int) ch));
                    } else {
                        sb.append(ch);
                    }
                }
            }
        }
        sb.append('"');
    }

    private static byte[] renderContainerWithPlaceholders(
            Path inputPdf,
            String docTitle,
            byte[] canonicalBytes,
            byte[] integrityRecordBytes,
            byte[] signatureBytes,
            byte[] manifestBytes
    ) throws Exception {
        try (PDDocument document = Loader.loadPDF(inputPdf.toFile())) {
            if (document.getVersion() < 1.7f) {
                document.setVersion(1.7f);
            }

            // Ensure strict PDF/A-3b ISO 19005-3 clause 6.1.13 compliance:
            // Apache FOP shares numeric page dimensions as indirect COSObjects on large multi-page PDFs,
            // which violates BBox/Rect direct number constraints in veraPDF.
            sanitizePdfA3Boxes(document);

            PDDocumentCatalog catalog = document.getDocumentCatalog();
            PDDocumentNameDictionary names = catalog.getNames();
            if (names == null) {
                names = new PDDocumentNameDictionary(catalog);
            }

            PDEmbeddedFilesNameTreeNode efTree = names.getEmbeddedFiles();
            Map<String, PDComplexFileSpecification> efMap = new LinkedHashMap<>();
            if (efTree != null && efTree.getNames() != null) {
                efMap.putAll(efTree.getNames());
            } else {
                efTree = new PDEmbeddedFilesNameTreeNode();
            }

            Calendar nowCal = Calendar.getInstance(TimeZone.getTimeZone(ZoneOffset.UTC));
            COSArray afArray = new COSArray();

            addAssociatedFile(document, efMap, afArray, "canonical-ai.md",
                    "text/markdown", "Alternative", canonicalBytes, nowCal, true);
            addAssociatedFile(document, efMap, afArray, "integrity-record.json",
                    "application/json", "Data", integrityRecordBytes, nowCal, false);
            addAssociatedFile(document, efMap, afArray, "integrity-record.sig",
                    "application/octet-stream", "Data", signatureBytes, nowCal, false);
            addAssociatedFile(document, efMap, afArray, "negotiation-manifest.json",
                    "application/json", "Data", manifestBytes, nowCal, true);

            efTree.setNames(efMap);
            names.setEmbeddedFiles(efTree);
            catalog.setNames(names);
            catalog.getCOSObject().setItem(COSName.getPDFName("AF"), afArray);

            XMPMetadata xmp = XMPMetadata.createXMPMetadata();
            PDFAIdentificationSchema pdfaSchema = xmp.createAndAddPDFAIdentificationSchema();
            pdfaSchema.setPart(3);
            pdfaSchema.setConformance("B");

            DublinCoreSchema dc = xmp.createAndAddDublinCoreSchema();
            dc.setTitle(docTitle);
            dc.addCreator("io.github.whatisbilalupto.pdf-ai-trust");

            XMPBasicSchema xmpBasic = xmp.createAndAddXMPBasicSchema();
            xmpBasic.setCreatorTool("io.github.whatisbilalupto.pdf-ai-trust");
            xmpBasic.setCreateDate(nowCal);
            xmpBasic.setModifyDate(nowCal);

            ByteArrayOutputStream xmpOut = new ByteArrayOutputStream();
            new XmpSerializer().serialize(xmp, xmpOut, true);
            PDMetadata metadata = new PDMetadata(document);
            metadata.importXMPMetadata(xmpOut.toByteArray());
            catalog.setMetadata(metadata);

            ByteArrayOutputStream pdfOut = new ByteArrayOutputStream();
            document.save(pdfOut);
            return pdfOut.toByteArray();
        }
    }

    private static void sanitizePdfA3Boxes(PDDocument document) throws IOException {
        COSName[] pageBoxKeys = {
                COSName.MEDIA_BOX,
                COSName.CROP_BOX,
                COSName.BLEED_BOX,
                COSName.TRIM_BOX,
                COSName.ART_BOX
        };
        for (PDPage page : document.getPages()) {
            for (COSName key : pageBoxKeys) {
                dereferenceArrayNumbers(page.getCOSObject(), key);
            }
            for (PDAnnotation annot : page.getAnnotations()) {
                dereferenceArrayNumbers(annot.getCOSObject(), COSName.RECT);
            }
            PDResources resources = page.getResources();
            if (resources != null) {
                for (COSName name : resources.getXObjectNames()) {
                    PDXObject xobj = resources.getXObject(name);
                    if (xobj instanceof PDFormXObject form) {
                        dereferenceArrayNumbers(form.getCOSObject(), COSName.BBOX);
                    }
                }
            }
        }
    }

    private static void dereferenceArrayNumbers(org.apache.pdfbox.cos.COSDictionary dict, COSName key) {
        if (dict == null || !dict.containsKey(key)) {
            return;
        }
        COSBase base = dict.getDictionaryObject(key);
        if (!(base instanceof COSArray arr)) {
            return;
        }
        COSArray resolved = new COSArray();
        resolved.setDirect(true);
        for (int i = 0; i < arr.size(); i++) {
            COSBase elem = arr.getObject(i);
            while (elem instanceof COSObject indirect) {
                elem = indirect.getObject();
            }
            if (elem instanceof COSNumber cn) {
                // Convert unconditionally to fresh direct COSFloat so COSWriter never aliases shared indirect COSInteger keys
                COSFloat fresh = new COSFloat(cn.floatValue());
                fresh.setDirect(true);
                resolved.add(fresh);
            } else {
                resolved.add(elem);
            }
        }
        dict.setItem(key, resolved);
    }

    private static void addAssociatedFile(
            PDDocument document,
            Map<String, PDComplexFileSpecification> efMap,
            COSArray afArray,
            String filename,
            String mimeType,
            String afRelationship,
            byte[] content,
            Calendar nowCal,
            boolean compress
    ) throws IOException {
        PDComplexFileSpecification fs = new PDComplexFileSpecification();
        fs.setFile(filename);
        fs.setFileUnicode(filename);
        fs.getCOSObject().setName(COSName.getPDFName("AFRelationship"), afRelationship);

        PDEmbeddedFile ef;
        if (compress) {
            ef = new PDEmbeddedFile(document);
            try (OutputStream os = ef.createOutputStream(COSName.FLATE_DECODE)) {
                os.write(content);
            }
        } else {
            ef = new PDEmbeddedFile(document, new ByteArrayInputStream(content));
        }
        ef.setSubtype(mimeType);
        ef.setSize(content.length);
        ef.setCreationDate(nowCal);
        ef.setModDate(nowCal);
        fs.setEmbeddedFile(ef);
        fs.setEmbeddedFileUnicode(ef);

        efMap.put(filename, fs);
        afArray.add(fs);
    }

    private static int indexOfUnique(byte[] haystack, byte[] needle, String label) {
        List<Integer> matches = new ArrayList<>();
        int limit = haystack.length - needle.length;
        for (int i = 0; i <= limit; i++) {
            if (haystack[i] != needle[0]) {
                continue;
            }
            boolean match = true;
            for (int j = 1; j < needle.length; j++) {
                if (haystack[i + j] != needle[j]) {
                    match = false;
                    break;
                }
            }
            if (match) {
                matches.add(i);
            }
        }
        if (matches.size() != 1) {
            throw new IllegalStateException(
                    "Expected exactly 1 occurrence of " + label + " in PDF bytes, found " + matches.size());
        }
        return matches.get(0);
    }

    private static String sha256OutsideTwoRanges(
            byte[] data,
            int off1, int len1,
            int off2, int len2
    ) throws Exception {
        int aStart = off1;
        int aEnd = off1 + len1;
        int bStart = off2;
        int bEnd = off2 + len2;
        if (aStart > bStart) {
            aStart = off2;
            aEnd = off2 + len2;
            bStart = off1;
            bEnd = off1 + len1;
        }
        if (aEnd > bStart) {
            throw new IllegalStateException("Excluded integrity stream byte ranges overlap");
        }
        MessageDigest md = MessageDigest.getInstance("SHA-256");
        md.update(data, 0, aStart);
        md.update(data, aEnd, bStart - aEnd);
        md.update(data, bEnd, data.length - bEnd);
        byte[] digest = md.digest();
        StringBuilder sb = new StringBuilder(digest.length * 2);
        for (byte b : digest) {
            sb.append(String.format("%02x", b));
        }
        return sb.toString();
    }

    private static String normalizeAlgorithm(String rawAlg) {
        if (rawAlg == null || rawAlg.isBlank() || rawAlg.startsWith("${")) {
            return DEFAULT_SIGNATURE_ALGORITHM;
        }
        String trimmed = rawAlg.trim();
        for (String supported : SIGNATURE_LENGTHS.keySet()) {
            if (supported.equalsIgnoreCase(trimmed)) {
                return supported;
            }
        }
        throw new IllegalArgumentException(
                "Unsupported signature algorithm '" + rawAlg + "'. Supported: " + SIGNATURE_LENGTHS.keySet());
    }

    private static final class KeyMaterial {
        final String algorithm;
        final MLDSAPrivateKeyParameters mldsaPrivateKey;
        final Ed25519PrivateKeyParameters ed25519PrivateKey;
        final byte[] publicSpkiDer;

        KeyMaterial(String algorithm, MLDSAPrivateKeyParameters mldsaPrivateKey, byte[] publicSpkiDer) {
            this.algorithm = algorithm;
            this.mldsaPrivateKey = mldsaPrivateKey;
            this.ed25519PrivateKey = null;
            this.publicSpkiDer = publicSpkiDer;
        }

        KeyMaterial(Ed25519PrivateKeyParameters ed25519PrivateKey, byte[] publicSpkiDer) {
            this.algorithm = "Ed25519";
            this.mldsaPrivateKey = null;
            this.ed25519PrivateKey = ed25519PrivateKey;
            this.publicSpkiDer = publicSpkiDer;
        }
    }

    private static byte[] encodeRfc9881SeedPkcs8(String alg, byte[] seed32) throws IOException {
        if (seed32.length != 32) {
            throw new IllegalArgumentException("Expected 32-byte ML-DSA seed, got " + seed32.length);
        }
        // RFC 9881 Section 6 seed-only PrivateKey CHOICE: [0] IMPLICIT OCTET STRING (tag 0x80, len 0x20)
        AlgorithmIdentifier algId = new AlgorithmIdentifier(MLDSA_OIDS.get(alg));
        return new PrivateKeyInfo(algId, new DERTaggedObject(false, 0, new DEROctetString(seed32))).getEncoded();
    }

    private static KeyMaterial keyMaterialFromDer(byte[] derBytes, String requestedAlg) throws IOException {
        if (derBytes.length == 32) {
            if ("Ed25519".equals(requestedAlg)) {
                Ed25519PrivateKeyParameters priv = new Ed25519PrivateKeyParameters(derBytes, 0);
                Ed25519PublicKeyParameters pub = priv.generatePublicKey();
                byte[] spkiDer = SubjectPublicKeyInfoFactory.createSubjectPublicKeyInfo(pub).getEncoded();
                return new KeyMaterial(priv, spkiDer);
            }
            MLDSAParameters params = MLDSA_PARAMS.get(requestedAlg);
            MLDSAPrivateKeyParameters priv = new MLDSAPrivateKeyParameters(params, derBytes);
            MLDSAPublicKeyParameters pub = priv.getPublicKeyParameters();
            byte[] spkiDer = org.bouncycastle.pqc.crypto.util.SubjectPublicKeyInfoFactory
                    .createSubjectPublicKeyInfo(pub).getEncoded();
            return new KeyMaterial(requestedAlg, priv, spkiDer);
        }

        PrivateKeyInfo pki = PrivateKeyInfo.getInstance(derBytes);
        ASN1ObjectIdentifier oid = pki.getPrivateKeyAlgorithm().getAlgorithm();

        // Check ML-DSA OIDs (handles RFC 9881 [0] IMPLICIT 0x80 0x20 <32B>, BC 1.79 0x04 0x20 <32B>, or expanded key)
        for (Map.Entry<String, ASN1ObjectIdentifier> entry : MLDSA_OIDS.entrySet()) {
            if (entry.getValue().equals(oid)) {
                String alg = entry.getKey();
                MLDSAParameters params = MLDSA_PARAMS.get(alg);
                byte[] inner = pki.getPrivateKey().getOctets();
                MLDSAPrivateKeyParameters priv;
                if (inner.length == 34 && (inner[0] == (byte) 0x80 || inner[0] == (byte) 0x04) && inner[1] == 0x20) {
                    byte[] seed = Arrays.copyOfRange(inner, 2, 34);
                    priv = new MLDSAPrivateKeyParameters(params, seed);
                } else if (inner.length == 32) {
                    priv = new MLDSAPrivateKeyParameters(params, inner);
                } else {
                    priv = (MLDSAPrivateKeyParameters) org.bouncycastle.pqc.crypto.util.PrivateKeyFactory.createKey(pki);
                }
                MLDSAPublicKeyParameters pub = priv.getPublicKeyParameters();
                byte[] spkiDer = org.bouncycastle.pqc.crypto.util.SubjectPublicKeyInfoFactory
                        .createSubjectPublicKeyInfo(pub).getEncoded();
                return new KeyMaterial(alg, priv, spkiDer);
            }
        }

        // Legacy Ed25519 (OID 1.3.101.112)
        Object keyObj = PrivateKeyFactory.createKey(pki);
        if (keyObj instanceof Ed25519PrivateKeyParameters edPriv) {
            Ed25519PublicKeyParameters edPub = edPriv.generatePublicKey();
            byte[] spkiDer = SubjectPublicKeyInfoFactory.createSubjectPublicKeyInfo(edPub).getEncoded();
            return new KeyMaterial(edPriv, spkiDer);
        }
        throw new IllegalArgumentException("Unsupported private key algorithm OID: " + oid);
    }

    /**
     * Key loading priority:
     * (1) -Dai.trust.private.key CLI property (--private-key)
     * (2) AI_TRUST_PRIVATE_KEY environment variable
     * (3) Auto-generated local dev keypair in keys/ (gitignored)
     */
    private static KeyMaterial resolveSigningKeys(String cliPrivateKey, Path keysDir, String requestedAlg) throws Exception {
        String candidate = null;
        if (cliPrivateKey != null && !cliPrivateKey.isBlank() && !cliPrivateKey.startsWith("${")) {
            candidate = cliPrivateKey.trim();
        } else {
            String envKey = System.getenv("AI_TRUST_PRIVATE_KEY");
            if (envKey != null && !envKey.isBlank()) {
                candidate = envKey.trim();
            }
        }

        if (candidate != null) {
            return parsePrivateKey(candidate, requestedAlg);
        }

        Files.createDirectories(keysDir);
        String prefix = "Ed25519".equals(requestedAlg)
                ? "ai-trust"
                : "ai-trust-" + requestedAlg.toLowerCase().replace("-", "");
        Path devPrivPath = keysDir.resolve(prefix + "-private.pem");
        Path devPubPath = keysDir.resolve(prefix + "-public.pem");

        if (Files.isRegularFile(devPrivPath)) {
            KeyMaterial km = parsePrivateKey(Files.readString(devPrivPath, StandardCharsets.UTF_8), requestedAlg);
            if (!Files.isRegularFile(devPubPath)) {
                writePem(devPubPath, "PUBLIC KEY", km.publicSpkiDer);
            }
            return km;
        }

        if ("Ed25519".equals(requestedAlg)) {
            Ed25519PrivateKeyParameters priv = new Ed25519PrivateKeyParameters(new SecureRandom());
            Ed25519PublicKeyParameters pub = priv.generatePublicKey();
            byte[] pkcs8Der = PrivateKeyInfoFactory.createPrivateKeyInfo(priv).getEncoded();
            byte[] spkiDer = SubjectPublicKeyInfoFactory.createSubjectPublicKeyInfo(pub).getEncoded();
            writePem(devPrivPath, "PRIVATE KEY", pkcs8Der);
            writePem(devPubPath, "PUBLIC KEY", spkiDer);
            System.out.println("[pdf-ai-trust] Generated local dev legacy Ed25519 keypair in " + keysDir.toAbsolutePath());
            return new KeyMaterial(priv, spkiDer);
        }

        byte[] seed = new byte[32];
        new SecureRandom().nextBytes(seed);
        MLDSAPrivateKeyParameters priv = new MLDSAPrivateKeyParameters(MLDSA_PARAMS.get(requestedAlg), seed);
        MLDSAPublicKeyParameters pub = priv.getPublicKeyParameters();
        byte[] pkcs8Der = encodeRfc9881SeedPkcs8(requestedAlg, seed);
        byte[] spkiDer = org.bouncycastle.pqc.crypto.util.SubjectPublicKeyInfoFactory
                .createSubjectPublicKeyInfo(pub).getEncoded();

        writePem(devPrivPath, "PRIVATE KEY", pkcs8Der);
        writePem(devPubPath, "PUBLIC KEY", spkiDer);
        System.out.println("[pdf-ai-trust] Generated local dev " + requestedAlg + " (FIPS 204) keypair in " + keysDir.toAbsolutePath());
        return new KeyMaterial(requestedAlg, priv, spkiDer);
    }

    private static KeyMaterial parsePrivateKey(String value, String requestedAlg) throws IOException {
        String raw = value.trim();
        if (!raw.contains("-----BEGIN") && !raw.contains("\n") && !raw.contains("\r")) {
            try {
                Path maybePath = Paths.get(raw);
                if (Files.isRegularFile(maybePath)) {
                    raw = Files.readString(maybePath, StandardCharsets.UTF_8).trim();
                }
            } catch (java.nio.file.InvalidPathException ignored) {
                // Treat as inline Base64 key material
            }
        }
        if (raw.contains("-----BEGIN")) {
            try (PemReader pemReader = new PemReader(new StringReader(raw))) {
                PemObject obj = pemReader.readPemObject();
                if (obj == null) {
                    throw new IllegalArgumentException("Invalid PEM private key");
                }
                return keyMaterialFromDer(obj.getContent(), requestedAlg);
            }
        }
        byte[] decoded = Base64.getDecoder().decode(raw.replaceAll("\\s+", ""));
        return keyMaterialFromDer(decoded, requestedAlg);
    }

    private static void writePem(Path outPath, String type, byte[] derBytes) throws IOException {
        StringWriter sw = new StringWriter();
        try (PemWriter pw = new PemWriter(sw)) {
            pw.writeObject(new PemObject(type, derBytes));
        }
        Files.writeString(outPath, sw.toString(), StandardCharsets.UTF_8);
    }

    private static byte[] signPayload(KeyMaterial keys, byte[] payload) throws Exception {
        if (keys.mldsaPrivateKey != null) {
            MLDSASigner signer = new MLDSASigner();
            signer.init(true, keys.mldsaPrivateKey);
            signer.update(payload, 0, payload.length);
            return signer.generateSignature();
        }
        Ed25519Signer signer = new Ed25519Signer();
        signer.init(true, keys.ed25519PrivateKey);
        signer.update(payload, 0, payload.length);
        return signer.generateSignature();
    }

    private static String sha256Hex(byte[] bytes) throws Exception {
        MessageDigest md = MessageDigest.getInstance("SHA-256");
        byte[] digest = md.digest(bytes);
        StringBuilder sb = new StringBuilder(digest.length * 2);
        for (byte b : digest) {
            sb.append(String.format("%02x", b));
        }
        return sb.toString();
    }

    private static Map<String, String> parseArgs(String[] args) {
        Map<String, String> opts = new HashMap<>();
        for (int i = 0; i < args.length; i++) {
            String arg = args[i];
            if (arg.startsWith("--")) {
                String key = arg.substring(2);
                if (i + 1 < args.length && !args[i + 1].startsWith("--")) {
                    opts.put(key, args[++i]);
                } else {
                    opts.put(key, "true");
                }
            }
        }
        return opts;
    }

    private static String requireOpt(Map<String, String> opts, String key) {
        String val = opts.get(key);
        if (val == null || val.isBlank()) {
            throw new IllegalArgumentException("Missing required option --" + key);
        }
        return val;
    }

    private static String stripExtension(String name) {
        int idx = name.lastIndexOf('.');
        return idx > 0 ? name.substring(0, idx) : name;
    }

    private static Map<String, String> parseYamlFrontmatter(String markdown) {
        Map<String, String> result = new HashMap<>();
        String normalized = markdown.replace("\r\n", "\n");
        if (!normalized.startsWith("---\n")) {
            return result;
        }
        int endIdx = normalized.indexOf("\n---\n", 4);
        if (endIdx < 0) {
            return result;
        }
        String block = normalized.substring(4, endIdx);
        for (String line : block.split("\n")) {
            int colon = line.indexOf(':');
            if (colon <= 0) {
                continue;
            }
            String k = line.substring(0, colon).trim();
            String v = line.substring(colon + 1).trim();
            if (v.length() >= 2 && v.startsWith("\"") && v.endsWith("\"")) {
                v = v.substring(1, v.length() - 1).replace("\\\"", "\"").replace("\\\\", "\\");
            }
            result.put(k, v);
        }
        return result;
    }
}
