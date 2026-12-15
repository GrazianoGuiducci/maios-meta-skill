# Model Parameter Engineering — practical operating knowledge

## Establish a research object

Describe the useful behavioral distinction and its reason before selecting a technical carrier. A model may correctly recite a principle yet fail to exercise it in a different context. A benchmark score may improve because a bottleneck was removed rather than a new faculty learned. Preserve the observations that discriminate these explanations.

Example research question: does a model distinguish an unresolved source from sufficient evidence, revise when relevant evidence arrives, and continue an already grounded decision when an irrelevant message arrives? Construct contrasting prompts with the same format and different causal conditions. Record the expected decisions and the reasons that distinguish them. Keep held-out formulations and unrelated tasks outside the intervention-design set. Treat this as a bounded behavior, not an implementation of a complete semantic kernel.

## Inspect the receiving model and means

For an authorized local model, identify the exact model and revision, license and original files. Inspect config, tokenizer and template, tensor index and dtype; record any quantization and runtime. For example, PyTorch with Transformers can inspect model modules and capture representations where supported; Safetensors can read checkpoint tensors without loading an entire second copy into memory. Tools such as NNsight and TransformerLens can support intervention studies on compatible architectures. Consult the current documentation of the selected tools and model before use.

A controlled study can capture selected activations and logits on contrastive cases, form candidate features, and compare the effect of replacing or intervening on those representations. Use equivalent inputs, decoding and instrumentation. A feature that predicts an outcome may be downstream of its cause. Compare no intervention, targeted intervention and a control intervention; avoid choosing a vector merely by matching a semantic label.

## Select the technical means

For a reversible representation experiment, an activation hook or representation adaptation can test a relationship without changing the saved checkpoint. A learned method such as ReFT requires its own data, configuration and evaluation. For a persistent local change, direct weight editing can use tensor operations and an explicitly recorded delta. A weight-space programming research environment may expose tensor inspection, forward passes, temporary interventions, delta construction and rollback to a research agent. The agent's ability to propose an edit is not evidence that the effect generalizes.

Where a behavior is distributed or no causal local mechanism has been found, use a separately versioned adaptation study rather than forcing a localized edit. LoRA learns low-rank updates; QLoRA uses a quantized frozen base with trainable adapters. Distillation or supervised training can use examples of decisions and their consequences, including cases where no change is appropriate. Keep base, adapter, merged model and runtime distinct.

External semantic methods and instruments can carry live knowledge, sources, evolving competences and authorized actions. A comparison with them is essential when the claimed function depends on more than a statistical model. Choose a hybrid architecture when its combined functions are useful; test the contribution of the combination rather than inferring it from separate component checks.

## A bounded numerical operation

For a weight matrix W with shape (output, input), a unit direction u in the output space, a set of columns C and intensity alpha:

    W_new[:, C] = W[:, C] - alpha * outer(u, u @ W[:, C])

At alpha = 1 the parallel component in the selected columns is removed and the orthogonal component is preserved in exact arithmetic. This is a mathematical transformation, not a way to discover a meaningful neural direction. A real direction must be supported by observations and causal evidence in the selected model. Retain the original values and the exact transformation.

Illustrative NumPy example on a small synthetic matrix (not a trained model):

    import numpy as np
    W = np.array([[2., 4., 7.], [3., 5., 8.]])
    u = np.array([1., 0.])
    C = [0, 1]
    B = W[:, C].copy()
    changed = B - np.outer(u, u @ B)
    W_new = W.copy()
    W_new[:, C] = changed
    assert np.allclose(u @ changed, 0)
    assert np.allclose(changed - np.outer(u, u @ changed),
                       B - np.outer(u, u @ B))
    assert np.array_equal(W_new[:, 2], W[:, 2])

The expected synthetic result is [[0, 0, 7], [3, 5, 8]]. The assertions illustrate numerical and scope checks only. They are not a model benchmark, causal localization or a demonstration of cognitive alignment.

## Form a reproducible comparative study

A useful study may include the unchanged model, the model with an external method, a temporary intervention, a versioned parameter delta or adapter, and a hybrid. Select only arms answering the question. Fix the model, tokenizer, template, inference parameters, seed where supported and token limits; retain prompts and outputs. Split development and held-out cases before designing changes. Record the evaluation criterion, denominator, failures, truncated outputs and uncertainty. Compare semantic correctness and ordinary capabilities, not just output format or one score. Include counterexamples and contexts in which the change should have no effect. Report a null or negative result without selecting only favorable examples.

A manifest for a model transformation can preserve: source model revision/hash, configuration and license; tensor name, shape and dtype; exact indices or delta file; transformation, rationale and causal evidence; development/held-out case identities; inference settings; observations and resource measurements; conversion state, regression checks and rollback. This is a practical record, not a required new schema. Keep original checkpoints unmodified, use a separate output or reversible overlay and verify restoration. Re-evaluate after quantization or conversion.

## Choose feasible resources

For N parameters at b bits, the idealized storage is N*b/8 bytes. A 9-billion-parameter model has approximately 18 GB of 16-bit weights, 9 GB at 8 bits or 4.5 GB at 4 bits before scales, metadata, runtime buffers, caches or activations. Training may add gradients, optimizer state and adapter storage. These are storage estimates, not minimum machine requirements. Measure the actual available RAM/VRAM, disk, model/runtime support and a bounded inference or loading trial. CPU-only experiments may be practical for small models but expensive for repeated inference; do not infer timing from GPU results. Tensor/shard access can avoid loading two entire checkpoints. Test the final quantized representation independently. Do not choose a checkpoint, download or purchase resources solely from this guide.

## Public technical starting points

These links are reference starting points, not a guarantee of current compatibility or a reproduced experiment. Verify versions and licenses for the receiving model.

- [PyTorch](https://pytorch.org/docs/stable/index.html)
- [Hugging Face Transformers](https://huggingface.co/docs/transformers/)
- [Safetensors](https://huggingface.co/docs/safetensors/)
- [NNsight](https://github.com/ndif-team/nnsight)
- [TransformerLens](https://github.com/TransformerLensOrg/TransformerLens)
- [Representation Fine-Tuning (ReFT)](https://arxiv.org/abs/2404.03592)
- [PEFT](https://huggingface.co/docs/peft/)
- [TRL](https://huggingface.co/docs/trl/)
- [Weight-Space Programming research](https://rikiyat.github.io/blog/weight-space-programming/)
- [Research logs and reconstruction tools](https://github.com/RikiyaT/lm_understand-logs)
- [LARQL](https://github.com/chrishayuk/larql)

Distinguish replicating a published delta from discovering a new edit. Read the original experiment, reconstruct only against its stated base revision and inspect its own evaluation conditions. A local reduced comparison is not the published benchmark. A research log or external result is not our own demonstrated performance.

## Continue from the actual result

Retain the source, tested function, observed outcomes, unresolved relations and the next useful experiment in the research owner's guide. Return the reusable knowledge to the model-engineering competence or external semantic method that should change. A synthetic numerical check, an actual model intervention, evaluation on unseen cases and a later use of learned competence are distinct evidence. When the receiving environment has no model or terminal access, form the question, evaluation design and technical handoff without claiming execution.
