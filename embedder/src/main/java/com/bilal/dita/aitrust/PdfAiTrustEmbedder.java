package com.bilal.dita.aitrust;

import com.fasterxml.jackson.core.util.DefaultIndenter;
import com.fasterxml.jackson.core.util.DefaultPrettyPrinter;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.ObjectWriter;
import com.fasterxml.jackson.databind.SerializationFeature;
import org.apache.pdfbox.Loader;
import org.apache.pdfbox.cos.COSArray;
import org.apache.pdfbox.cos.COSName;
import org.apache.pdfbox.pdmodel.PDDocument;
import org.apache.pdfbox.pdmodel.PDDocumentCatalog;
import org.apache.pdfbox.pdmodel.PDDocumentNameDictionary;
import org.apache.pdfbox.pdmodel.PDEmbeddedFilesNameTreeNode;
import org.apache.pdfbox.pdmodel.common.PDMetadata;
import org.apache.pdfbox.pdmodel.common.filespecification.PDComplexFileSpecification;
import org.apache.pdfbox.pdmodel.common.filespecification.PDEmbeddedFile;
import org.apache.pdfbox.text.PDFTextStripper;
import org.apache.xmpbox.XMPMetadata;
import org.apache.xmpbox.schema.DublinCoreSchema;
import org.apache.xmpbox.schema.PDFAIdentificationSchema;
import org.apache.xmpbox.schema.XMPBasicSchema;
import org.apache.xmpbox.xml.XmpSerializer;
import org.bouncycastle.crypto.params.Ed25519PrivateKeyParameters;
import org.bouncycastle.crypto.params.Ed25519PublicKeyParameters;
import org.bouncycastle.crypto.signers.Ed25519Signer;
import org.bouncycastle.crypto.util.PrivateKeyFactory;
import org.bouncycastle.crypto.util.PrivateKeyInfoFactory;
import org.bouncycastle.crypto.util.SubjectPublicKeyInfoFactory;
import org.bouncycastle.jce.provider.BouncyCastleProvider;
import org.bouncycastle.util.io.pem.PemObject;
import org.bouncycastle.util.io.pem.PemReader;
import org.bouncycastle.util.io.pem.PemWriter;

import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.PrintStream;
import java.io.StringReader;
import java.io.StringWriter;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.security.MessageDigest;
import java.security.SecureRandom;
import java.security.Security;
import java.text.Normalizer;
import java.time.Instant;
import java.time.ZoneOffset;
import java.time.format.DateTimeFormatter;
import java.util.Base64;
import java.util.Calendar;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.TimeZone;

/**
 * PDF/A-3 Associated Files (/AF) embedder for DITA-OT pdf-ai-trust.
 * Computes SHA-256 cross-layer bindings, signs integrity-record.json with Ed25519,
 * and embeds all four trust layers inside the PDF Document Catalog.
 */
public final class PdfAiTrustEmbedder {

    private static final String SCHEMA_VERSION = "1.0.0";
    private static final String CANONICAL_FORMAT = "text/markdown; variant=canonical-dita-v1";
    private static final String VISIBLE_CANONICALIZER = "pdfbox-3.0.8:sort=true:nfkc:ws-collapse";

    private static final ObjectMapper CANONICAL_MAPPER = new ObjectMapper()
            .configure(SerializationFeature.ORDER_MAP_ENTRIES_BY_KEYS, true);
    private static final ObjectWriter CANONICAL_WRITER = CANONICAL_MAPPER.writer(
            new DefaultPrettyPrinter().withObjectIndenter(new DefaultIndenter("  ", "\n")));

    static {
        if (Security.getProvider(BouncyCastleProvider.PROVIDER_NAME) == null) {
            Security.addProvider(new BouncyCastleProvider());
        }
    }

    private PdfAiTrustEmbedder() {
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
        Path keysDir = Paths.get(opts.getOrDefault("keys-dir", "keys"));
        String visibleNormalized = extractNormalizedVisibleText(inputPdf);
        String visibleTextSha256 = sha256Hex(visibleNormalized.getBytes(StandardCharsets.UTF_8));
        String canonicalLayerSha256 = sha256Hex(canonicalBytes);

        byte[] manifestBytes = buildNegotiationManifestBytes();
        String manifestSha256 = sha256Hex(manifestBytes);

        String bindingInput = visibleTextSha256 + canonicalLayerSha256 + manifestSha256;
        String wholeDocBindingSha256 = sha256Hex(bindingInput.getBytes(StandardCharsets.UTF_8));

        KeyMaterial keys = resolveSigningKeys(cliPrivateKey, keysDir);
        String keyId = sha256Hex(keys.publicSpkiDer);

        byte[] integrityRecordBytes = buildIntegrityRecordBytes(
                docId,
                visibleTextSha256,
                canonicalLayerSha256,
                manifestSha256,
                wholeDocBindingSha256,
                keyId,
                issuerUrl
        );
        byte[] signatureBytes = signEd25519(keys.privateKey, integrityRecordBytes);

        embedAssociatedFiles(
                inputPdf,
                outputPdf,
                docTitle,
                canonicalBytes,
                integrityRecordBytes,
                signatureBytes,
                manifestBytes
        );

        System.out.println("[pdf-ai-trust] Embedded PDF/A-3 /AF layers -> " + outputPdf.toAbsolutePath());
        System.out.println("[pdf-ai-trust] doc_id=" + docId + " key_id=" + keyId);
        System.out.println("[pdf-ai-trust] visible_text_sha256=" + visibleTextSha256);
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
        // Strip soft hyphens and zero-width formatting artifacts
        String cleaned = nfkc.replace("\u00AD", "").replace("\u200B", "").replace("\uFEFF", "");
        return cleaned.replaceAll("\\s+", " ").trim();
    }

    private static byte[] buildNegotiationManifestBytes() throws Exception {
        Map<String, Object> manifest = new LinkedHashMap<>();
        manifest.put("canonical_format", CANONICAL_FORMAT);
        manifest.put("fallback_policy", "REJECT_ON_MISMATCH");
        manifest.put("required_capabilities", List.of("gfm_tables", "bound_captions", "semantic_footnotes"));
        manifest.put("schema_version", SCHEMA_VERSION);
        manifest.put("supported_versions", List.of(SCHEMA_VERSION));
        String json = CANONICAL_WRITER.writeValueAsString(manifest) + "\n";
        return json.getBytes(StandardCharsets.UTF_8);
    }

    private static byte[] buildIntegrityRecordBytes(
            String docId,
            String visibleSha,
            String canonicalSha,
            String manifestSha,
            String wholeDocSha,
            String keyId,
            String issuerUrl
    ) throws Exception {
        Map<String, Object> record = new LinkedHashMap<>();
        record.put("canonical_layer_sha256", canonicalSha);
        record.put("doc_id", docId);
        record.put("generated_utc", DateTimeFormatter.ISO_INSTANT.format(Instant.now()));
        if (issuerUrl != null && !issuerUrl.isBlank()) {
            record.put("issuer_url", issuerUrl.trim());
        }
        record.put("key_id", keyId);
        record.put("manifest_sha256", manifestSha);
        record.put("schema_version", SCHEMA_VERSION);
        record.put("signature_algorithm", "Ed25519");
        record.put("visible_text_canonicalizer", VISIBLE_CANONICALIZER);
        record.put("visible_text_sha256", visibleSha);
        record.put("whole_document_binding_sha256", wholeDocSha);
        String json = CANONICAL_WRITER.writeValueAsString(record) + "\n";
        return json.getBytes(StandardCharsets.UTF_8);
    }

    private static void embedAssociatedFiles(
            Path inputPdf,
            Path outputPdf,
            String docTitle,
            byte[] canonicalBytes,
            byte[] integrityRecordBytes,
            byte[] signatureBytes,
            byte[] manifestBytes
    ) throws Exception {
        Path tempOut = Files.createTempFile(outputPdf.toAbsolutePath().getParent(), "pdf-ai-trust-", ".pdf");
        try {
            try (PDDocument document = Loader.loadPDF(inputPdf.toFile())) {
                if (document.getVersion() < 1.7f) {
                    document.setVersion(1.7f);
                }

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
                        "text/markdown", "Alternative", canonicalBytes, nowCal);
                addAssociatedFile(document, efMap, afArray, "integrity-record.json",
                        "application/json", "Data", integrityRecordBytes, nowCal);
                addAssociatedFile(document, efMap, afArray, "integrity-record.sig",
                        "application/octet-stream", "Data", signatureBytes, nowCal);
                addAssociatedFile(document, efMap, afArray, "negotiation-manifest.json",
                        "application/json", "Data", manifestBytes, nowCal);

                efTree.setNames(efMap);
                names.setEmbeddedFiles(efTree);
                catalog.setNames(names);
                catalog.getCOSObject().setItem(COSName.getPDFName("AF"), afArray);

                // Ensure PDF/A-3b XMP identification metadata is present
                XMPMetadata xmp = XMPMetadata.createXMPMetadata();
                PDFAIdentificationSchema pdfaSchema = xmp.createAndAddPDFAIdentificationSchema();
                pdfaSchema.setPart(3);
                pdfaSchema.setConformance("B");

                DublinCoreSchema dc = xmp.createAndAddDublinCoreSchema();
                dc.setTitle(docTitle);
                dc.addCreator("bilal");

                XMPBasicSchema xmpBasic = xmp.createAndAddXMPBasicSchema();
                xmpBasic.setCreatorTool("com.bilal.dita.pdf-ai-trust");
                xmpBasic.setCreateDate(nowCal);
                xmpBasic.setModifyDate(nowCal);

                ByteArrayOutputStream xmpOut = new ByteArrayOutputStream();
                new XmpSerializer().serialize(xmp, xmpOut, true);
                PDMetadata metadata = new PDMetadata(document);
                metadata.importXMPMetadata(xmpOut.toByteArray());
                catalog.setMetadata(metadata);

                document.save(tempOut.toFile());
            }

            Files.createDirectories(outputPdf.toAbsolutePath().getParent());
            Files.move(tempOut, outputPdf, java.nio.file.StandardCopyOption.REPLACE_EXISTING);
        } finally {
            Files.deleteIfExists(tempOut);
        }
    }

    private static void addAssociatedFile(
            PDDocument document,
            Map<String, PDComplexFileSpecification> efMap,
            COSArray afArray,
            String filename,
            String mimeType,
            String afRelationship,
            byte[] content,
            Calendar nowCal
    ) throws IOException {
        PDComplexFileSpecification fs = new PDComplexFileSpecification();
        fs.setFile(filename);
        fs.setFileUnicode(filename);
        fs.getCOSObject().setName(COSName.getPDFName("AFRelationship"), afRelationship);

        PDEmbeddedFile ef = new PDEmbeddedFile(document, new ByteArrayInputStream(content));
        ef.setSubtype(mimeType);
        ef.setSize(content.length);
        ef.setCreationDate(nowCal);
        ef.setModDate(nowCal);
        fs.setEmbeddedFile(ef);
        fs.setEmbeddedFileUnicode(ef);

        efMap.put(filename, fs);
        afArray.add(fs);
    }

    private static final class KeyMaterial {
        final Ed25519PrivateKeyParameters privateKey;
        final byte[] publicSpkiDer;

        KeyMaterial(Ed25519PrivateKeyParameters privateKey, byte[] publicSpkiDer) {
            this.privateKey = privateKey;
            this.publicSpkiDer = publicSpkiDer;
        }
    }

    /**
     * Key loading priority:
     * (1) -Dai.trust.private.key CLI property (--private-key)
     * (2) AI_TRUST_PRIVATE_KEY environment variable
     * (3) Auto-generated local dev keypair in keys/ (gitignored)
     */
    private static KeyMaterial resolveSigningKeys(String cliPrivateKey, Path keysDir) throws Exception {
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
            Ed25519PrivateKeyParameters priv = parsePrivateKey(candidate);
            Ed25519PublicKeyParameters pub = priv.generatePublicKey();
            byte[] spkiDer = SubjectPublicKeyInfoFactory.createSubjectPublicKeyInfo(pub).getEncoded();
            return new KeyMaterial(priv, spkiDer);
        }

        Files.createDirectories(keysDir);
        Path devPrivPath = keysDir.resolve("ai-trust-private.pem");
        Path devPubPath = keysDir.resolve("ai-trust-public.pem");

        if (Files.isRegularFile(devPrivPath)) {
            Ed25519PrivateKeyParameters priv = parsePrivateKey(Files.readString(devPrivPath, StandardCharsets.UTF_8));
            Ed25519PublicKeyParameters pub = priv.generatePublicKey();
            byte[] spkiDer = SubjectPublicKeyInfoFactory.createSubjectPublicKeyInfo(pub).getEncoded();
            if (!Files.isRegularFile(devPubPath)) {
                writePem(devPubPath, "PUBLIC KEY", spkiDer);
            }
            return new KeyMaterial(priv, spkiDer);
        }

        Ed25519PrivateKeyParameters priv = new Ed25519PrivateKeyParameters(new SecureRandom());
        Ed25519PublicKeyParameters pub = priv.generatePublicKey();
        byte[] pkcs8Der = PrivateKeyInfoFactory.createPrivateKeyInfo(priv).getEncoded();
        byte[] spkiDer = SubjectPublicKeyInfoFactory.createSubjectPublicKeyInfo(pub).getEncoded();

        writePem(devPrivPath, "PRIVATE KEY", pkcs8Der);
        writePem(devPubPath, "PUBLIC KEY", spkiDer);
        System.out.println("[pdf-ai-trust] Generated local dev Ed25519 keypair in " + keysDir.toAbsolutePath());
        return new KeyMaterial(priv, spkiDer);
    }

    private static Ed25519PrivateKeyParameters parsePrivateKey(String value) throws IOException {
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
                return (Ed25519PrivateKeyParameters) PrivateKeyFactory.createKey(obj.getContent());
            }
        }
        byte[] decoded = Base64.getDecoder().decode(raw.replaceAll("\\s+", ""));
        if (decoded.length == 32) {
            return new Ed25519PrivateKeyParameters(decoded, 0);
        }
        return (Ed25519PrivateKeyParameters) PrivateKeyFactory.createKey(decoded);
    }

    private static void writePem(Path outPath, String type, byte[] derBytes) throws IOException {
        StringWriter sw = new StringWriter();
        try (PemWriter pw = new PemWriter(sw)) {
            pw.writeObject(new PemObject(type, derBytes));
        }
        Files.writeString(outPath, sw.toString(), StandardCharsets.UTF_8);
    }

    private static byte[] signEd25519(Ed25519PrivateKeyParameters privateKey, byte[] payload) {
        Ed25519Signer signer = new Ed25519Signer();
        signer.init(true, privateKey);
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
