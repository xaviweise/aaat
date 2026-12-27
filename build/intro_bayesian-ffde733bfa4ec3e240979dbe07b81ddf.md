(intro_bayesian)=
# Bayesian Modelling

## Introduction 

Probability theory, interpreted as a calculus for reasoning under uncertainty, is the common thread running through much of modern algorithmic trading and quantitative finance. This chapter develops the **Bayesian** perspective: one in which probabilities represent degrees of belief that are updated consistently as new evidence arrives. Starting from first principles (Cox's derivation of probability as an extension of logic), we build up a toolkit that spans statistical inference, machine learning, and sequential decision-making.

The chapter is organized as follows. The opening section establishes the foundations of Bayesian probability: Bayes' theorem, prior and posterior distributions, and methods for assigning prior probabilities when data is scarce. We then cover **Bayesian decision theory**, which links probabilistic beliefs to optimal actions via a loss function; this includes the connections between mean, median, and MAP estimators, and closes with **Thompson Sampling** as a principled strategy for exploration–exploitation in sequential decisions. The next sections address **Bayesian Machine Learning**: Bayesian learning and prediction, online updating, and model selection via Bayes factors. We then develop **Bayesian Linear Regression** in detail, including conjugate priors, the predictive distribution, and the connection to Gaussian Processes. The chapter continues with **Probabilistic Graphical Models** (Bayesian Networks and Markov Random Fields), which provide the language for {ref}`intro_causal` and {ref}`rfq_models`. It closes with **latent variable models** covering Gaussian Mixture Models, Hidden Markov Models, and the Kalman filter, with parameter estimation via the EM algorithm.

## Bayesian probability

The greek philosopher Aristotle formally introduced the field of Logic as the tool of deduction and therefore one of the main tools of scientific progress.  Logic allows to derive conclusions based on propositions that are taken for granted. Those propositions might have been themselves derived in a logical way, or might be principles that cannot be derived themselves, the starting building blocks of any theory or discipline. 

A fundamental principle of logic is that of the "excluded third", for which a given proposition can only be either true or false, but there is not a third option. Therefore, logic is based on the assumption of complete certainty about the propositions, both the premises and the conclusions. But most of our knowledge (if not all, as defended by empiricists like David Hume) is uncertain, therefore we need a tool that allows us to derive conclusions from uncertain premises. Under the so-called Bayesian school of probability, such a tool is probability theory, whose rules, that were inferred for the analysis of more specific toy cases like games of chance, we will see that turn out to apply to the wider case of reasoning under uncertainty.  

In the Bayesian interpretation, a probability is a *statement of our degree of belief in a proposition*. For instance, the proposition "Apple stock will close tomorrow at a higher price than today" is, from today's point of view, neither true nor false. The application of logic is limited to situations where we have already observed the price of Apple tomorrow, and therefore we know if the proposition is true or false. However, we might be interested in making decisions today based on our confidence in the proposition without having to wait to know its trueness: we might trigger different trading strategies whose profits are linked to Apple stock depending on the degree of confidence on the proposition. Such way of reasoning happens in all spheres of our lives, where we are always looking ahead to an uncertain future: from minor decisions like which clothes to wear on a given day, to major ones like which professional career to follow. 

What probability theory offers is a tool to be able to derive consistently degrees of belief on certain outcomes based on the degrees of belief on the premises. In our previous example, with probability theory we could potentially compute the probability of profit from a certain trading strategy based on the probability of Apple trading higher tomorrow. Our brains are capable of doing such calculations intuitively in familiar situations, but such intuition breaks down quickly in unfamiliar domains, when probabilities are very small, or when there is a large number of assumptions or outcomes. Probability as an extension of logic can compute these probabilities in any situation. 

As we mentioned above, the actual rules to operate consistently with probabilities were inferred initially in the analysis of specific problems like games of chance or combinatorial problems, as done by mathematicians like Bernoulli and de Moivre in the 18th century. In the same century, reverend Thomas Bayes would write about application of probability theory to more general problems of reasoning under uncertainty, hence the name Bayesian school. It is important, however, to remark that Bayes was not the first author to attach such interpretation to probability, nor the one that would really formalize it as a proper theory of inference. That would be really Laplace, who successfully showed how to use the rules of probability to assign probabilities to propositions of interest to the scientific domain, the most famous probably being his work inferring the mass of Saturn from noisy observations. 

That we can operate with the rules of probability theory to work on degrees of belief was not, however, properly analyzed until the work of the physicist Richard Cox in the 20th century. In his work from 1946, he starts from the basic idea of quantifying our degree of belief in a proposition by associating a real number to it, without necessarily linking it to probabilities. The only condition is that the larger the number, the larger must be our degree of belief. Then, he moves onto imposing consistency rules using logical reasoning:

*  If we specify how much we believe a proposition X is true, we are implicitly specifying how much we believe it is false

*  If we specify how much we believe a proposition Y is true, and then how much another proposition X is true, given that Y is true, then we are implicitly specifying how much we believe both X and Y to be true

Then, using Boolean logic and ordinary algebra, he found that consistency constrains these real numbers associated to our degree of belief to follow the rules of probability theory: 

$$\begin{aligned}
P(X) + P(\bar{X}) = 1 \; \textrm{(sum rule)} \\  
P(X,Y) = P(X|Y) P(Y)  \; \textrm{(product rule)}
\end{aligned}$$

where $\bar{X}$ denotes the proposition that X is false. Therefore, if we are bound to use the rules of logical reasoning, we can see that our degrees of belief can be rigorously mapped to probability theory. 

These rules are just the basic building blocks from probability theory. Many other results can be derived from them, for instance the infamous Bayes' theorem, which is a simple consequence of the product rule. Since
we can write the product rule either way in terms of X or Y:

$$P(X,Y) = P(X|Y) P(Y) = P(Y|X) P(X)$$

Then:

$$P(X|Y) = \frac{P(Y|X) P(X)}{P(Y)}$$

which is Bayes's theorem. We can also derive the marginalization rule:

$$P(X) = \sum_Y P(X, Y) = \sum_Y P(X | Y) P(Y)$$

by taking the continuum limit starting from a discrete and complete set of events. We leave it as an exercise for the interested reader.

The work of Cox was continued by E.T. Jaynes, who would extensively work on the interpretation of probability as an extension of deductive logic, and tackle many of the controversial views on this interpretation (like the role of prior probabilities, which we will discuss later on). Another typical criticism is its supposedly lack of objectivity  as a universal theory of knowledge, since degrees of belief are attached to individuals and therefore they lack the objectivity needed for consensual agreement on the validity of a proposition. As Jaynes points out, such subjectivity disappears if we introduce explicitly the set of information available to the observers: two rational observers with the same information available must agree on the degrees of belief assigned to a proposition, otherwise either they are not rational or they don't share the same information. We can formalize this by introducing the set of information available, $I$ into the definition of the probabilities, namely $P(X|I)$.

### Probability as an extension of logic 

So far we have seen how we can map the rules of consistent reasoning based on degrees of belief to probability theory. Let us now go back to the link to deductive logic. A basic syllogism in logic is 

$$A \implies B$$

So if $A$ is true, then $B$ is true. Let us discuss a few ways this syllogism is affected by uncertainty.

A first situation happens when the proposition $A \implies B$ itself is true, but we only have a degree of belief on $A$, expressed by probability $P(A)$. If we are interested in the degree of belief on $B$, We can use the marginalization rule to write $P(B) = P(B|A) P(A) + P(B|\bar{A})P(\bar{A})$. Since the proposition $A \implies B$ is translated into $P(B|A) = 1$, hence $P(B) = P(A) + P(B|\bar{A})P(\bar{A}) = P(A)(1- P(B|\bar{A})) + P(B|\bar{A})$. As expected, if $P(A) = 1$ then $P(B) = 1$, in agreement with deductive logic. However, when $P(A) < 1$ the degree of belief on $B$ depends on the other potential mechanisms that can trigger $B$ when $A$ is false, quantified by $P(B|\bar{A})$ 

A second situation is when proposition $A \implies B$ is true, but we observe $B$ and not $A$. In this case we can use Bayes theorem:

$$P(A|B) = \frac{P(B|A) P(A)}{P(B|A) P(A) + P(B|\bar{A})P(\bar{A})}$$

Again, since $P(B|A) = 1$, this simplifies to:

$$P(A|B) = \frac{P(A)}{P(A) + P(B|\bar{A})P(\bar{A})}$$

In this case, the probability of $A$ contingent to the observation of $B$ depends, as in the previous case, on the other ways that B can be triggered when $A$ is false, but also on the so-called *prior* probability of A, $P(A)$, i.e. the degree of belief on A that we had before observing B. In the same language, $P(A|B)$ is called a *posterior* probability. A key consequence of this result is that $P(A|B) > P(A)$, since $P(B|\bar{A}) < 1$ (otherwise we could not have P(B|A) = 1), and therefore the denominator $P(A) + P(B|\bar{A})P(\bar{A}) < P(A) + P(\bar{A}) = 1$. Despite the uncertainty, knowledge of $B$ always increases our degree of belief on $A$, i.e. we can derive useful knowledge out of the domain of deductive logic.

Prior and posterior probabilities play a key role in Bayesian probability theory. Bayes theorem allows us to consistently update our *prior* degrees of belief (probabilities) based on new observations, in the form of *posterior* degrees of belief. As it happens with premises in deductive logic, prior probabilities can themselves be the result of previous inferences, although at some point they might need to be provided based on different considerations than previous observations, that might not be recorded systematically. Since they are inherent to Bayesian reasoning, critics of this theory have pointed them out as a weakness, an artificial requirement that biases the conclusions that other theories could just infer from the available observations.

 In reality, those alternative theories are the ones that make hidden assumptions that effectively set the prior probabilities to naive choices in an uncontrolled way. Bayesian probability is only mathematically stating the obvious: our degree of belief on a proposition is not only driven by a given set of observations, there is always potentially prior information that can be used to improve our estimations. And in the rare case when it is not, there are also ways to assign consistently prior probabilities, as we will see in the next section.

### Assigning prior probabilities

Theoretically, every prior probability could be written as a posterior probability conditional to previously observed data. This chain of probabilities can be exhausted in two ways: 1) because we don't have on record any relevant data from which to compute posterior probabilities, 2) because such data does not exist, i.e. the proposition under analysis is completely agnostic to any data previously observed. Of course the latter makes for a deep philosophical discussion, which could be easily carried out to the beginning of the observed universe. In all practical terms, is case 1) the one we are faced with. 

When there is not relevant data recorded to compute posterior probabilities that serve as priors for later computations, we need to find a different way to assign prior probabilities. The general idea is to exploit known properties or constraints of the problem analyzed.

A popular idea is assigning priori probabilities based on symmetries of the problem. In particular, we can use De Moivre's computation of probability as a ratio of possible outcomes where a certain proposition is true:

$$P(\textrm{A}) = \frac{\#\textrm{outcomes where A happens}}{\#\textrm{total number of outcomes}}$$

This definition is suitable for situations like dice games where 1) the outcomes are countable, 2) there is a symmetry in each outcome, in the sense that they can be considered equiprobable.

A more general principle is that of maximum entropy, which generalizes the Moivre's rule to more complicated propositions where our prior knowledge is based on limitations or constraints on the valid outcomes. Let us consider for simplicity a discrete set of outcomes $i = 1, ..., N$ (which are themselves an exhaustive set of exclusive propositions), each with an a priori probability $p_i$ that we want to determine. The entropy of this probability distribution is given, using Shannon's definition, by: 

$$S = -\sum_i p_i \log p_i$$

The motivation for the entropy function is that it can be seen as arguably the most simple functional form that  consistently quantifies the uncertainty of a probability distribution, versus other potential assignments like $\sum_i p_i^2$ for instance that can be seen to run into inconsistencies. 

If we admit not having more information about a specific problem apart from the possible outcomes, we can assign as prior probabilities those that maximize entropy, conditional of course to be a complete set of probabilities, i.e. they sum up to 1. We include this restriction by using a Lagrange multiplier, so our objective function reads:

$$L = -\sum_i p_i \log p_i + \lambda (\sum_i p_i -1)$$

We can now maximize this Lagrangian with respect to each $p_i$, although out of symmetry we can see that any permutation $i \rightarrow j$ leaves the functional invariant, so the solution must be $p_1 = ... = p_N$ and using the constraint this means $p_i = 1/N$ which recovers De Moivre's rule. 

More interesting are cases where we have extra restrictions. For instance, let us assume that our prior knowledge includes a restriction on the mean of a random variable that takes values $x_1, ..., x_N$ under each outcome, so we know:

$$\bar{X} = \sum_i p_i x_i$$

Our constraint maximization problem now reads:

$$L = -\sum_i p_i \log p_i + \lambda_1 (\sum_i p_i -1) + \lambda_2 (\sum_i p_i x_i - \bar{X})$$

Notice that the symmetry argument does no longer hold, so we take derivatives to find the extreme:

$$\frac{\partial L}{\partial p_i} = -1 - \log p_i + \lambda_1 + \lambda_2 x_i = 0 $$

The solution is 

$$p_i = \frac{e^{\lambda_2 x_i}}{Z}$$

where $Z$ is a normalization constant, usually called the *partition function* in Statistical Physics applications. This is an exponential or Gibbs distribution for the random variable $x$. The Lagrange multiplier $\lambda_2$ is related to the average $\bar{X}$ by means of the constraint:

$$ \sum_i x_i p_i = \frac{1}{Z} \sum_i x_i e^{\lambda_2 x_i} = \frac{d \log Z}{d \lambda_2} = \bar{X}$$
 
This also points out to a general property of the partition function in which the moments of the distribution can be computed by taking derivatives of the partition function with respect of $\lambda_2$. It is usual to rewrite this term as $\lambda_2 = 1 / T$, with T called the temperature in analogy to Statistical Physics. 

Let us consider a final case in which we add a second restriction on the second moment of the distribution of the random variable $x$, namely $\sum_i p_i x_i^2 = \bar{X_i^2}$. The restricted optimization target now reads:

$$L = -\sum_i p_i \log p_i + \lambda_1 (\sum_i p_i -1) + \lambda_2 (\sum_i p_i x_i - \bar{X}) + \lambda_3 (\sum_i p_i x_i^2 - \bar{X^2})$$

Computation of the extreme yields:

$$\frac{\partial L}{\partial p_i} = -1 - \log p_i + \lambda_1 + \lambda_2 x_i + \lambda_3 x_i^2 = 0 $$

The solution can be written as:

$$p_i \propto e^{\lambda_3(x_i + \frac{\lambda_2}{2\lambda_3})^2}$$

which properly normalized can be quickly recognized as a Gaussian distribution. As pointed out by Jaynes, that the Gaussian distribution is the maximum entropy distribution for a problem in which we know the mean and variance (via its second order momentum), can be seen as a motivation for its pervasiveness in all sorts of domains. It is a natural prior distribution for problems where we have knowledge of the *scale* of likely values of the phenomenon under observation.

To close this discussion, let us touch upon the question of *non-informative* priors, which seek to describe a situation in which there is not relevant knowledge a prior about the problem. It turns out this is not a simple topic, and such situation needs to be described with more precision. At the very least, we need to specify what we are ignorant about. Take the example of a parameter we are uncertain about, and we parametrize our belief about this parameter using a distribution with the form: $f(\nu, \sigma)$, where $\nu$ is a location parameter and $\sigma$ is a scale parameter. This setup encompasses multiple real cases where we express our knowledge in terms of a most likely range of values. For instance, if $f$ corresponds to a normal distribution, the range given by $\nu \pm \sigma$ has a probability of approximately 68% of containing the true value of the parameter, according to our beliefs. What does it mean to have a non-informative prior in this case? Since we are already introducing some prior information in the structure of the problem, we can not really say that we are fully ignorant, so we need to be more precise. 

A useful way to express such ignorance with precision is by using transformation groups and invariants of the problem. In this example, we could argue that having knowledge about the scale $\sigma$ means that our prior $f(\nu, \sigma)$ changes under a transformation of scale: $\sigma \rightarrow a \sigma$. As commented by Jaynes (page 379), if a scale transformation makes the problem appear different to us, then we must have some prior information about the absolute scale. The same argument can be applied to the location $\nu$: if a change of location $\nu \rightarrow \nu + b$ affects our view of the problem, then we must have some prior information about the location of the parameter. If we change variables in a distribution it must hold: 

$$g(\nu', \sigma') d\nu' d\sigma' = f(\nu, \sigma) d\nu d\sigma$$

In our case, since $\nu' = \nu + b$ and $\sigma' = a \sigma$, computing the Jacobian:

$$g(\nu', \sigma') = a^{-1} f(\nu, \sigma)$$

Now we can express the conditions for a non-informative prior by stating that such change of variables shall not make any difference to our prior distribution, since otherwise we would have indeed some knowledge about the scale or location of the problem. This means:

$$g(\nu, \sigma) = f(\nu, \sigma)$$

Therefore:

$$f(\nu + b, a\sigma) = a^{-1} f(\nu, \sigma)$$

This equation must hold for any $a$ and $b$. Let us take $a = 1$, in this case $f(\nu + b, \sigma) = f(\nu, \sigma)$ which means that the function cannot depend on $\nu$, hence $f(\nu, \sigma) = \phi(\sigma)$. The resulting equation for a general $a$ is $\phi(a \sigma) = a^{-1} \phi(\sigma)$ whose general solution is $\phi(\sigma) = \text{const}/\sigma$. Therefore, the non-informative prior for this problem is: 

$$f(\nu, \sigma) = \frac{\text{const}}{\sigma}$$

which corresponds to the so-called *Jeffrey's non-informative prior* for this particular problem. As mentioned, this prior is relevant for instance in the particular but very common case when we model our beliefs using a Gaussian distribution. Ignorance about the location or scale of the distribution of this parameter can only be consistently encoded by using the Jeffrey's prior.

### Bayesian inference and hypothesis testing

Bayes' theorem can be used as the main tool to guide a theory of rational inference under uncertainty, providing us with a way to quantify the quality of a hypothesis $H$ about the world based on the evidence (observations) available $E$:

$$P(H|E) = \frac{P(E|H)}{P(E)} P(H)$$

A high score is achieved in different ways:
* When the prior probability of the hypothesis is high, meaning that the hypothesis was belief to be true even before analyzing the evidence.
* When the ratio $\frac{P(E|H)}{P(E)}$ is high, meaning that the probability of the evidence under the hypothesis is higher than the probability in general of the evidence. This means that evidence that is generally thought to be unlikely (meaning that $P(E)$ was small), when explained by the hypothesis (i.e. $P(E|H)$ is now high), provides a stronger score to the hypothesis than those cases in which the evidence was generally probable in any case ($P(E)$ is high). Of course the reverse is also true: when a theory fails to explain evidence that is generally considered likely, then the score for this hypothesis will be lower.

One strength of Bayesian hypothesis testing is that it correctly captures many attributes attached to the way scientific research is normally conducted:
* Scientists seek to test hypothesis by deriving predictions that are relatively unlikely. For the most precise case of a deterministic prediction, this means that $P(E|H) = 1$, and $P(E)$ is small. This way, the ratio $P(E|H) / P(E)$ is large, providing a strong support to the hypothesis in case the prediction is verified empirically.
* Scientists that disagree on the validity of a hypothesis will score different prior probabilities to $H$. However, if predictions that are strongly attributed to this hypothesis (and weakly to alternative ones) are confirmed, their posterior probabilities will tend to converge since the scientist that attached a lower prior probability for $H$ will also attach naturally a lower probability to the prediction overall, $P(E)$, by virtue of Bayes' theorem:

    $$P(E) = P(E|H)P(H) + P(E|\bar{H})P(\bar{H}) = P(H) + P(E|\bar{H})P(\bar{H})$$

    This scientist therefore will need to update her posterior probability by a factor $1/P(E)$ larger than the one that originally believed in the truth of the hypothesis, since, assuming that $P(E|\bar{H}) < 1$, then:

    $$P(H) + P(E|\bar{H})P(\bar{H}) =  P(H)(1-P(E|\bar{H})) + P(E|\bar{H})$$

    and hence $P(E)$ is smaller for the scientist who attributes a lower prior probability to $P(H)$. This implies a larger update of the posterior relative to the prior for the skeptic scientist, which implies a convergence in posteriors with the other scientist. 

* Scientists score higher hypotheses whose predictions have been validated multiple times independently, but the marginal increase in the score tends to decrease with the number of repetitions. In terms of Bayes' theorem, this is reflected in the fact that as a prediction is validated thanks to evidences $E_i$ in agreement with the prediction, $P(E_1) < P(E_2) < P(E_3) <...$, and given the upper bound $P(E) \leq 1$, the convergence rate necessarily decreases when enough evidence is accumulated. The mechanism is the same as in the previous argument regarding scientists with different priors for a given hypothesis.
* Finally, scientists tend to prefer simple global explanations that cover multiple evidences to ad-hoc ones. The Bayesian framework incorporates this idea by attaching a small prior probability to ad-hoc mechanisms. This way, if we have a general hypothesis $H$ and we attach to it an ad-hoc hypothesis $H_A$ to explain some specific evidence, then, since $P(H \cap H_A) \leq \min(P(H), P(H_A))$, the combined hypothesis starts with a small prior probability due to the introduction of the ad-hoc hypothesis. A classical example of ad-hoc hypotheses is the use of epicycles by Ptolemaeous in the 2nd century AD to account for the observed planet orbits under the general hypothesis that the sun and the rest of the planets were orbiting around the Earth. A Bayesian approach would directly imply a low probability for this ad-hoc extension of the theory to account for the observations. 

A typical criticism of Bayesian hypothesis testing is that theoretically, to compute $P(E)$, we would need to consider all the possible alternative hypotheses, including many we might not be aware of. However, in many practical inference scenarios, the question of interest is to score relatively conflicting pairs of hypothesis, e.g. $H_1$ and $H_2$. But a relative score can be computed by dividing their posterior probabilities under the same evidence:

$$\frac{P(H_1|E)}{P(H_2|E)} = \frac{P(E|H_1)}{P(E|H_2)}\frac{P(H_1)}{P(H_2)}$$

When using this relative score, then $P(E)$ is cancelled since it is common to both scores, removing the need to consider other hypotheses.

### Bayesian decision theory

Bayesian theory is a tool for reasoning, but reasoning itself is a tool to make decisions. When we make inferences about the world, we are mostly trying to use this information to guide our behavior, our choices. Examples abound, ranging from the quotidian:

* We would like to predict tomorrow's weather, because we want to decide if we will be working from home or commuting to the office

or the academic:

* A scientist wants to assess if a new hypothesis or theory has enough support to be accepted with respect to previous ones with respect to an observed phenomenon. 

In the context of the topics covered in this book, some examples could be the following:

* A trader (human or algorithmic) wants to estimate the value of an economic indicator and compare it with the market consensus, in order to make decisions about which positions to take
* A dealer wants to predict demand for a financial instrument in order to set prices. 

Bayesian probability as discussed so far only evaluates probabilities taking into account our state of knowledge. To use these probabilities to make decisions we need to extend our framework. Following the work of Abraham Wald, a framework for decisions consists on the triplet $(\theta_i, D_j, L_{ij})$ where:

* $\theta_i$ enumerates the potential states of the world that are relevant to the outcome associated with a decision. In our previous examples, for instance, the different levels of demand for the financial instrument, or if actual inflation is above or below market consensus. Within the Bayesian probability framework, we also assign posterior probabilities $P(\theta_i |I)$ to each state of the world, where $I$ is the set of information available at the time of making the decision.
* $D_j$ enumerates the set of possible decisions that can be made. In the first example, the positions taken by the trader to benefit from the inflation forecast. In our second example, the decision is the price that will be quoted for the instrument. Notice that nothing in the framework prevents that the probabilities $P(\theta_i |I)$ depend on the decision taken, since the decision is taken as well using information contained in $I$. For example, when choosing a price for an instrument, the actual demand will likely depend on the price chosen, i.e. the state of the world is affected by our decision.
* $L_{ij}$ is a function that assigns a numerical loss (or gain, if negative) to making decision $j$ when the state of the world turns out to be $i$. In the example of the trader, we can quantify the profit or loss associated to the positions taken after the actual inflation indicator is released and the market moves accordingly. The dealer quoting a financial instrument might want to maximize profits, i.e. price times realized demand at this price, in a full round trip in which the instrument is bought and later sold. 

In our present discussion of decision theory, we will limit ourselves to setups where we can isolate the effect of a single decision in the loss function, i.e. future decisions are considered independently. If the loss function depends not only on current decisions but also future ones, the problem becomes more complex and is the subject of *Stochastic Optimal Control Theory*, that we will address in a separate chapter. Such a problem is also the domain of *Reinforcement Learning Theory*, which we will also address later, but the approach is different in the sense that this framework skips the explicit probabilistic modelling of the environment and directly tries to find which decisions minimize losses.

Once we have specified the elements necessary for decision making, we need a specific criterion to evaluate the quality of the decisions. A natural one is minimization of expected loss under the posterior probability distribution:

$$D^* = \text{argmin}_{D_j} \sum_i P(\theta_i|D_j, I) L_{ij}$$

where we have explicitly introduced the decision $D_j$ in the posterior probability to reflect the possibility that our decisions influence the state of the world that will be selected. 

This decision rule is general enough to capture a variety of real situations. Let us consider for instance the case in which we know that the state of the environment is not selected at random but there is an adversary that will select the state that maximizes our loss given our choice. In this scenario $P(\theta_i|D_j, I) = 1_{i = \text{argmax}_i L_{ij}}$. Plugging this expression into the decision rule:

$$D^* = \text{argmin}_{D_j} \text{max}_i L_{ij}$$

This is called the minimax rule, since the optimal strategy is to choose the decision that corresponds to the lowest maximum loss across the states of the world. 

Another typical setup is related to parameter estimation. In Bayesian theory, when making a probabilistic model for a specific problem, we model the parameters of the distribution as random variables themselves, in order to quantify our degrees of belief in the different values that these parameters can have, both a priori before we see any relevant data and a after that. Bayes theorem is again the tool to consistently update our beliefs given the new empirical evidence. At some point, though, we might need to make decisions that involve a representative point estimation of the value of the parameters. For instance, in our pricing example, client demand is a probabilistic model that links demand with prices quoted and other features. When we want to decide on an optimal price to quote, we need to decide on a specific set of parameters that describe the demand. A natural choice could be to take the mean of the parameters, meaning that our optimal prices will maximize expected demand. But such estimation does not take into account potential trade-offs when using parameters that turn out to deviate from the ones actually driving the process. The business impact of quoting a too conservative price and therefore reducing the number of clients might be asymmetric to the case where the price is too aggressive. In this context, the optimal point estimation (or *estimator*, using the jargon of statistics) depends on the cost of choosing a value that differs from the actual one, which is of course unknown. The optimal estimation problem reads then:

$$\hat{\theta} = \text{argmin}_{\hat{\theta}} \int d\theta P(\theta| I) L(\theta, \hat{\theta})$$

where we have used the continuous version of the expression which suits better the problem of parameter estimation. Notice that in this case the decision is about the value of the parameters that we will use as estimator, and the state of the world is the actual value of the parameter. Depending on the loss function chosen, different estimators solve this equation. Let us discuss the most typical setups:

**Quadratic error**: $L(\theta, \hat{\theta}) = (\theta - \hat{\theta})^2$. This error is symmetric and penalizes larger errors more with respect to the correct value of the parameter. The penalty increases marginally for larger errors as well. The estimation equation corresponds to the mean squared error (MSE)  functional:

$$\hat{\theta} = \text{argmin}_{\hat{\theta}} \int d\theta P(\theta| I)  (\theta - \hat{\theta})^2$$

We take the derivative with respect to $\hat{\theta}$ to find the extreme of this equation:

$$\int d\theta P(\theta| I)  (-2) (\theta - \hat{\theta}) = 0 \rightarrow \hat{\theta} = \int d\theta P(\theta| I) \theta = \bar{\theta}$$

which can be easily proved to be a minimum. Hence, the optimal estimator for this loss function is the mean of the posterior distribution. The mean is a natural candidate as an estimator in many real-life problems. This derivation shows under which conditions it makes sense for parameter estimation, namely when estimation errors are penalized quadratically.

**Absolute error**: $L(\theta, \hat{\theta}) = |\theta - \hat{\theta}|$. This loss function also penalizes larger errors more and is symmetrical, but the marginal rate of growth of the penalty is constant, not increasing as in the quadratic case. The estimation equation corresponds to the mean absolute error (MAE) functional:

$$\hat{\theta} = \text{argmin}_{\hat{\theta}} \int d\theta P(\theta| I)  |\theta - \hat{\theta}|$$

We can rewrite this equation to simplify finding the extreme:

$$\int d\theta P(\theta| I)  |\theta - \hat{\theta}| = \int_{\hat{\theta}}^{\infty} P(\theta| I) (\theta - \hat{\theta})- \int_{-\infty}^{\hat{\theta}} P(\theta| I) (\theta - \hat{\theta}) $$

Taking the derivative with respect to $\hat{\theta}$, we get the condition:

$$\int_{\hat{\theta}}^{\infty} P(\theta| I) = \int_{-\infty}^{\hat{\theta}} P(\theta| I) $$

which is the definition of the median, hence $\hat{\theta} = \text{median}(P(\theta|I))$. This sheds light on the potential use of this loss function: the median is usually considered a more robust estimator against the presence of outliers than the mean. An estimator based on the quadratic error gets more influenced by the behavior of the distribution in the tails than the absolute error. 

**Delta error**: $L(\theta, \hat{\theta}) = -\delta(\theta - \hat{\theta})$. When using this error, we only care about being exactly right. If we are wrong, we don't care about the magnitude of the error. The optimal estimation equation reads then:

$$\hat{\theta} = \text{argmin}_{\hat{\theta}} -\int d\theta P(\theta| I) \delta(\theta - \hat{\theta})= \text{argmax}_{\hat{\theta}} P( \hat{\theta}| I) $$

which we recognize directly as the mode of the posterior distribution: $\hat{\theta} = \text{mode}(P(\theta|I))$. Interestingly, if we apply Bayes' theorem and we considered a prior $P(\theta)$ that is constant around the high likelihood region, we have: 

$$\text{argmax}_{\hat{\theta}} P( \hat{\theta}| I) \simeq \text{argmax}_{\hat{\theta}} P( I | \hat{\theta})$$

which is the well-known Maximum Likelihood Estimator (MLE), used extensively in most real life statistical modelling and Machine Learning problems. Its wide recognition as a useful parameter estimation technique must be acknowledged, with the disclaimer of the many assumptions that it requires to be considered an optimal estimator. Bayesian theory and decision theory help us to understand the assumptions required to consider this family of estimator an optimal choice, in contrast with other statistical frameworks which only focus on desirable mathematical properties of the estimators derived. 

### Bayesian exploration: Thompson Sampling

The decision framework introduced above assumes that the posterior distribution $P(\theta|I)$ is fixed when the decision is made. In many practical applications, however, the decision itself generates new observations that update the posterior: the dealer who quotes a price observes whether the client hits or misses, the clinician who prescribes a treatment observes the patient outcome, the algorithm that sets a bid price on an auction observes whether it won. This sequential structure introduces a fundamental **exploration–exploitation trade-off**: should the decision-maker commit to the currently best-known action (exploitation), or try less certain alternatives in order to gather information that may improve future decisions (exploration)?

A natural Bayesian approach to this trade-off is **Thompson Sampling** (also known as posterior sampling or probability matching). The idea is to sample the unknown model parameters from their current posterior and act as if those sampled parameters were the true ones:

1. Sample model parameters: $\theta_{\text{sampled}} \sim P(\theta | \mathcal{D}_n)$, where $\mathcal{D}_n$ is the dataset accumulated up to round $n$.
2. Choose the action that is optimal under the sampled parameters: $a^* = \arg\max_a \mathbb{E}[R | a, \theta_{\text{sampled}}]$.
3. Execute action $a^*$, observe outcome, and update the posterior: $P(\theta | \mathcal{D}_{n+1}) \propto P(\text{outcome} | a^*, \theta) P(\theta | \mathcal{D}_n)$.

**Exploitation** arises naturally because, most of the time, the sampled parameters will be close to the posterior mean (the current best estimate), and the optimal action under the mean is also the optimal action under a typical sample. **Exploration** arises because the posterior is not a point mass: occasionally the sampler will draw parameters from the tail of the posterior, temporarily favoring a less-tried action. As data accumulates and the posterior concentrates, exploration decays automatically without requiring a separate tuning schedule.

**Application: Bayesian demand estimation.** In the dynamic pricing setting described in {ref}`rfq_models`, a dealer continuously estimates a demand curve $D(\delta; w) = Q e^{-w_1 \delta}$ from historical price–demand pairs $\mathcal{D}_n = \{(\delta_i, d_i)\}_{i=1}^n$. Using log-linearization ($\log d_i = \log Q - w_1 \delta_i + \varepsilon_i$) and a Gaussian prior $w \sim \mathcal{N}(w_0, \Lambda_0)$, the posterior remains Gaussian (see {numref}`Section %s <blr-section>`):

$$w | \mathcal{D}_n, \sigma^2 \sim \mathcal{N}(\mu_n, \Lambda_n)$$

Thompson Sampling in this setting samples a weight vector from the posterior and uses it to compute the revenue-maximizing spread:

$$w_{\text{sampled}} \sim \mathcal{N}(\mu_n, \Lambda_n)$$
$$\delta^*_{\text{sampled}} = \arg\max_\delta \; \delta \cdot D(\delta; w_{\text{sampled}}) = \frac{1}{w_{1,\text{sampled}}}$$

where the last equality uses the closed-form solution for the exponential demand curve. The dealer quotes $\delta^*_{\text{sampled}}$, observes the client's response, and updates the posterior.

As the posterior $\mathcal{N}(\mu_n, \Lambda_n)$ narrows with more data, the sampled weights concentrate around $\mu_n$ and Thompson Sampling converges to pure exploitation. The trade-off is thus controlled automatically by the posterior uncertainty, which offers a principled alternative to heuristic $\epsilon$-greedy or UCB (Upper Confidence Bound) strategies. Thompson Sampling is known to achieve asymptotically optimal regret (the cumulative loss from not always choosing the best action) in a broad class of sequential decision problems, making it an attractive choice whenever the Bayesian model is well-specified.

### Example: estimating the probability of heads in a coin toss experiment

Let us discuss the classical probability example of a coin toss experiment. First we discuss the setup, which is typically omitted in most discussions. The setup of the problem will shape our prior knowledge. Let us assume some individual will toss a coin $N$ times, and our goal is to predict the probability that the next toss will yield heads ("H") and not tails ("T"). This is written as:

$$P(H|D_N)$$

where $D_N$ is a sequence of $N$ observations, heads or tails. Part of our prior knowledge assumes that the individual tossing the coin is not particularly skilled, so the initial conditions of each experiment are relatively randomized. Our object of interest can be reduced to the distribution of mass in the coin, which makes it a fair or unfair coin. Since such distribution, in the end, influences the probability that a given toss yields heads or tails, which we denote $p_H$, we can make this quantity our object of inference. Notice that given a specific coin with initial random toss conditions, we can assume that $p_H$ is completely determined by the physical properties of the coin, so it can be known if those properties are observed. Of course we don't have such information so we can only provide estimations in the form of probabilities that $p_H$ have different values. Such probabilities are Bayesian, in the sense that they reflect our relative degrees of belief on each potential value of $p_H$, in the form of a probability distribution $P(p_H)$.

Notice that this setup is not something that might be necessarily taken for granted. As discussed by Jaynes, one could potentially prepare a setup where a robot or a highly skilled person can control the initial conditions, to the point of being able to determine the outcome each time. If this is the case, our inference is not necessary uniquely about the mass distribution of the coin, but also about the skill or setup involved in the experiment. 

Another source of potential prior knowledge concerns the possibility that the coin has identical faces, i.e. two tails or two heads. If the individual has shown us the coin beforehand, such knowledge belongs to the prior information, e.g. if we have seen that it has tails and heads then we already know that $P(p_H = 0) = 0$ and $P(p_H = 1) = 0$. If we have seen only one face, e.g. tails, we can discard $P(p_H = 1)$ but not $P(p_H = 0)$. It seems clear that in many practical situations prior knowledge about the problem consists on statements about the probability at the corners, i.e. $p_H=0$ or $p_H=1$. We can use then the maximum entropy principle to propose a prior distribution that incorporates this knowledge. 

Instead of directly working with restrictions on $p_H$, let us encode them in terms of the logarithm, $\log p_H$. The rationale is that it makes it more natural to discuss probabilities that are infinitesimally close to $0$ and $1$. Arguably, working on the logarithm of probabilities is more natural to human brains, the same as happens with other types of intensities like noise, where the use of logarithms (i.e. decibels) is standard. Human brains struggle to see the difference between $p_H = 0.001$ or $p_H = 0.0001$, but in many practical applications the distinction is relevant. Jaynes actually proposes to work on logarithms of probabilities in general. 

For consistency with the previous discussion on the maximum entropy principle, let us work in a set of discrete values for the probabilities $p_{H,i}$, $i = 1, N$,  although we could generalize to a continuous functional. The Lagrangian for the problem reads:

$$L = \sum_i P(p_{H,i}) \log P(p_{H,i}) + \lambda_1 (\sum_i P(p_{H,i})-1) + \lambda_2 (\sum_i P(p_{H,i})\log p_{H,i} - ELP_0) + \lambda_3 (\sum_i P(p_{H,i}) \log (1 - p_{H,i}) - ELP_1) $$

where we have set the restrictions over the expected value of the log-probabilities, i.e. $E[\log p_H] = \sum_i P(p_{H,i})\log p_{H,i}$ and $E[\log p_T] = \sum_i P(p_{H,i})\log(1 - p_{H,i})$. 

The extreme of this function with respect to $P(p_{H,i})$, which is the unknown, is:

$$1 + \log P(p_{H,i}) + \lambda_1 + \lambda_2 \log p_{H,i}
+ \lambda_3 \log (1-p_{H,i}) = 0$$

whose solution is:

$$P(p_{H,i}) = e^{1 + \lambda_1}p_{H,i}^{\lambda_2}
(1-p_{H,i})^{\lambda_3}$$

If we apply the normalization constraint and redefine $\lambda_1$ and $\lambda_2$ we get as a result a Beta distribution:

$$P(p_{H,i}) = \frac{p_{H,i}^{\alpha-1}
(1-p_{H,i})^{\beta-1}}{B(\alpha, \beta)}$$

where $B(\alpha, \beta)$ is the beta function. We can now go back to the continuous limit so we have:

$$P(dp_{H}) = \frac{p_{H}^{\alpha-1}
(1-p_{H})^{\beta-1}}{B(\alpha, \beta)} dp_H = f(p_H) d p_H$$


where $f(p_H)$ is the probability density function (pdf) of $p_H$. That the beta distribution is the maximum entropy prior is particularly convenient for the inference of $p_H$, since it has the interesting property of being conjugate to the likelihood of observations following a Bernoulli distribution, which is the natural model for observations of identically and independently distributed (i.i.d.) random variables, each representing a coin toss. If we have a sequence of $N$ observations of coin tosses, which we denoted as $D_N$ above, our best inference for $p_H$ is given by:

$$f(p_H|D_N) = \frac{P(D_N|p_H) f(p_H)}{P(D_N)}$$

where we have applied Bayes' theorem. The likelihood function is $P(D_N|p_H)$ which for a Bernoulli random variable (and a given specific sequence of coin tosses) reads:

$$P(D_N|p_H) = p_H^{n_H} (1-p_H)^{N-n_H}$$

where $n_H$ is the number of times we have observed heads $H$ in the sequence. When we say that the Beta distribution is conjugated to the Bernoulli likelihood we mean that the posterior distribution is again a Beta distribution with updated parameters. The denominator in Bayes theorem can be computed using:

$$p(D_N) = \int P(D_N|p_H) f(p_H) dp_H = \frac{1}{B(\alpha, \beta)}\int p_H^{n_H + \alpha - 1} (1-p_H)^{N - n_H + \beta - 1} dp_H = \frac{B(n_H + \alpha, N - n_H + \beta)}{B(\alpha, \beta)} $$

Therefore the posterior is:

$$f(p_{H}) = \frac{p_{H}^{n_H + \alpha-1}
(1-p_{H})^{N-n_H + \beta-1}}{B(n_H + \alpha, N - n_H + \beta)}$$

which is Beta distribution with updated parameters. This result not only simplifies inference by a simple rule of updating the parameters of the distribution, it also provides an intuitive interpretation for the Beta prior parameters: we can interpret $\alpha$ as a prior number of heads observations, and correspondingly $\beta$ is a prior number of tails. This does not mean that we have really observed those, since otherwise it would not be part of the prior, but it is a convenient parametrization of the prior belief. For example, $\alpha = \beta = 1$, which in the Beta distribution corresponds to an uniform prior, would be equivalent to someone who has observed one instance of heads and one of tails. This is not a minor piece of information, since it means that both values are plausible, discarding for example the possibility that we have a two heads or two tails coin. 

Therefore, the uniform prior, an intuitive candidate for a non-informative prior in this setup, is actually not such: it can actually be interpreted as a prior where we assume that both heads and tails are plausible. A full non-informative prior is, in this case, best parametrized by $\alpha = \beta = 0$, i.e. no observations at all, which yields a distribution of the form:

$$f(p_H) \propto \frac{1}{p_H (1- p_H)}$$

This distribution is unfortunately ill-defined, since it cannot be normalized. It corresponds to *Jeffrey's non-informative prior* for this setup: as shown by Jaynes (pages 382-385), it can be derived using an invariance argument describing a state of knowledge in which any evidence does not provide relevant information about $p_H$. We leave to the interested reader to check the argument in his book. 

Let us now see the effect of the prior on the inference provided by Bayes' theorem on the parameter $p_H$. As we have seen, when we use the Beta distribution to model the prior, the posterior distribution is also a Beta distribution with updated parameters. This simplifies considerably the calculations of the posterior probability. We could still use other priors that might suit better our modelling needs, at the price of numerical estimation of the posterior probability. We stick, though, with the Beta distribution prior. In order to have a simple description of the posterior, we use decision theory to choose the best point estimator that minimizes the square error, which as we discussed before corresponds to the mean of the posterior distribution. We could use other estimators if they suit better our particular use case. In the case of the mean, if we use the Beta prior it is given by: 

$$\bar{p}_H = \frac{n_H + \alpha}{N + \alpha + \beta}$$

which shows explicitly the influence of the prior on the estimation, via the parameters $\alpha$ and $\beta$. Interestingly, the choice of $\alpha = \beta = 1$ does yield:

$$\bar{p}_H = \frac{n_H + 1}{N + 2}$$

which reinforces our interpretation of the Beta prior parameters as a number of effective prior observations of heads and tails, with the uniform prior corresponding to a single heads and tails. The non-informative prior, though, where $\alpha = \beta = 0$, corresponds to:

$$\bar{p}_H = \frac{n_H}{N}$$

which corresponds to the widespread rule according to which probabilities shall be estimated as frequencies. In this light, such interpretation only makes sense when using a non-informative prior and the squared error as our loss function to build point estimators. 

We generate numerically random numbers following a Bernoulli distribution with probability $p_H = 0.3$, and we see the effect on the posterior distribution of having an increasingly large number of samples available, for different choices of priors. 

For the first simulation, we start with the uniform prior, which as we have discussed is the one that is mistakenly considered as *non-informative*. This prior corresponds to $\alpha = \beta = 1$ in the Beta distribution, which plays the role of having effectively two prior *observations*, one where heads was observed, the other tails.  In the following figure, we can see that the posterior moves relatively quickly (with 50 observations) around the correct range of values and to have a relatively confident and correct estimation around 300 observations. We use the mean and the standard deviation to characterize the posterior probability distribution.  

```{figure} figures/BernoulliUniformPrior.png
:name: fig:BernoulliUniformPrior
:width: 8in
Posterior probability for the probability of heads on a random simulation of a coin with underlying probability $p_H = 0.3$. Every subplot corresponds to 50 new observations. The first one corresponds to the prior, in this case a uniform one: $\alpha = \beta = 1$ in the Beta distribution prior. We characterize the posterior probability using the mean and the standard deviation of the posterior probability. 
```

A similar result is achieved using Jaynes' *non-informative* prior, as shown in the next figure. This is achieved by taking the limit $\alpha, \beta \rightarrow 0$, i.e. zero effective prior *observations*. Despite the strong bias towards the extreme values of the distribution, this does not prevent that the posterior incorporates quickly the information from the observations, at the same rate as the uniform prior in this numerical simulation. 

```{figure} figures/BernoulliJaynesPrior.png
:name: fig:BernoulliJaynesPrior
:width: 8in
Posterior probability for the probability of heads on a random simulation of a coin with underlying probability $p_H = 0.3$. Every subplot corresponds to 50 new observations. The first one corresponds to the prior, for which we choose a non-informative one for this simulation, which we proxy using $\alpha = \beta = 10^{-6}$. We characterize the posterior probability using the mean and the standard deviation of the posterior probability. Despite the strong biased towards the extremes, this choice does not affect the speed of convergence towards the true value.
```

Finally, we use a prior that contains meaningful prior information, albeit erroneous one, since the prior distribution assumes that $p_H$ has a mean value of $0.5$ with a standard deviation of $0.064$. This corresponds to a Beta distribution with $\alpha = \beta = 30$, which we interpret as 60 effective prior observations. In this case, a larger number of real observations is required to override the effect of the prior. For instance, with $50$ observations the estimation is still half way between the prior one and the real one in this simulation. For $400$ observations, the estimation is still influenced by the prior. It takes around $1000$ observations to converge to the real value.   

```{figure} figures/BernoulliBiasedPrior.png
:name: fig:BernoulliBiasedPrior
:width: 8in
Posterior probability for the probability of heads on a random simulation of a coin with underlying probability $p_H = 0.3$. Every subplot corresponds to 50 new observations. The first one corresponds to the prior. In this case, we choose a prior relatively confident of a value of $0.5$ for $p_H$, corresponding to a choice $\alpha = \beta = 30$. We characterize the posterior probability using the mean and the standard deviation of the posterior probability. The plots show a slow convergence to the true value due to the effect of the prior information into the estimation.
```

Such result could suggest that is always better to choose non-informative priors given the penalty of using wrong prior information. However, as shown in the following figure, having good prior estimation can speed up the process of learning with respect to the case of using non-informative priors. We choose in this case a prior with $\alpha = 18, \beta = 42$, which corresponds to a prior mean of $0.3$ and standard deviation $0.059$. This choice corresponds to the same number of effective prior *observations* as the previous case, to provide a meaningful comparison.

```{figure} figures/BernoulliUnbiasedPrior.png
:name: fig:BernoulliUnbiasedPrior
:width: 8in
Posterior probability for the probability of heads on a random simulation of a coin with underlying probability $p_H = 0.3$. Every subplot corresponds to 50 new observations. The first one corresponds to the prior, which in this case has a correct prior belief on the value of $p_H$. This corresponds in this case to a choice $\alpha = 18, \beta = 42$. We characterize the posterior probability using the mean and the standard deviation of the posterior probability. The plots show a quick convergence to the true value with high confidence.
```

## Bayesian Machine Learning

One of the main advantages of Bayesian theory is its simplicity and coherence. The toolkit presented in the previous section can be used in principle to evaluate the probability of any hypotheses conditional to the available information. In modern Machine Learning (ML), specific emphasis is placed on two families of hypotheses:
* Hypotheses on the value of parameters of a given model. This is the *learning* task in the ML jargon. From a Bayesian point of view, as we saw in the previous section, they are simply stated as posterior distributions of parameters given the available information, in particular observations in a *training set*: $P(\theta|D)$. Recall that the outcome are probability distributions. If we want to reduce parameter estimation to point estimators, Bayesian theory needs to be complemented with Decision theory.
* Hypotheses on the future value of observations. This is the *prediction* task in the ML jargon. In Bayesian theory, this can be again written in terms of a posterior probability, in this case on the values of unobserved data $\bf{x}$ given the available observed data: $P({\bf x}|D)$

Bayesian Machine Learning is therefore an application of Bayesian theory to the hypotheses of interest in Machine Learning, namely learning and prediction. Let us have a closer look to them. 

### Bayesian learning

As mentioned, in Bayesian theory, learning from data is a result of the application of the Bayes' theorem to an existing prior probability distribution. In terms of Machine Learning problems, it can be applied both to supervised  learning problems, where we model the probability of a target $t$ (continuous in regression, discrete in classification) conditional to a set of features $\bf{x}$ and some observed data $\it{D}$:

$$p(t|\bf{x}, \it{D})$$

or to unsupervised machine learning problems, where we model the probability of a data point $\bf{x}$ given some observed data $\it{D}$:

$$p(\bf{x}| \it{D})$$

We start by modelling these probability distributions with a prior distribution, specified by a set of parameters $\bf{\theta}$. Recall that in the Bayesian paradigm, these parameters are also modelled with a probability distribution, whose prior is:

$$P(\bf{\theta} | \bf{\alpha})$$

where $\bf{\alpha}$ are hyper-parameters of this prior distribution.
Now we observe some data $\it{D}$ which includes observations of the target and the features. Bayesian learning means updating the distribution of the parameters that define the predictive distribution after observing new data, i.e.:

$$P(\bf{\theta} | \it{D}, \bf{\alpha}) = \frac{P(\it{D}| \bf{\theta}, \bf{\alpha}) P(\bf{\theta}|\bf{\alpha})}{P(\it{D}| \bf{\alpha})} $$

In general, the posterior distribution of the parameters will not have a closed-form, due to the difficulty of computing the denominators (the evidence). There are typically four approaches to tackle this problem:
* As we saw in the previous section, in the particular case where we use conjugate priors, the posterior can be computed analytically. For a conjugate prior, the posterior belongs to the same family of distributions as the prior, with updated parameters.
* Laplace approximation: in this case the posterior distribution is approximated by a Gaussian by using a second order expansion of the log probability of the posterior around its maximum (MAP, *Maximum a Posteriori*). We will discuss it later in this section
* Monte Carlo methods, which aim to generate samples from the posterior distribution, despite not having a closed form. In particular, Markov Chain Monte Carlo (MCMC) methods are the most popular ones, which rely on building a Markov Chain that asymptotically converges to the posterior.
* Variational methods, which seek to analytically approximate the posterior by finding the closest one from a more simple family of distributions (e.g. Gaussian ones). For a distance between distributions, the Kullback–Leibler divergence is typically used. A particular case of a variational methods is that of Mean Field Theory, widely used in Statistical Physics, in which the posterior distribution is approximated by the distribution of a set of independent latent factors. 

For an introduction to the most computational demanding methods like MCMC and Variational Methods, a good starting reference is {cite:p}`BMCP2021`.

#### Bayesian online learning

Bayesian learning is particularly suitable for online (or mini batch) learning. In this case, the prior distribution is the result of previous learning, and the posterior updates this prior as new data arrives. In the strictly online limit, this means every time a new observation arrives. Formally, this means:

$$P(\bf{\theta} | \it{D}_t, \bf{\alpha}) = P(\bf{\theta} | \it{d}_t,\it{D}_{t-1}, \bf{\alpha}) = \frac{P(\it{d}_t| \it{D}_{t-1}, \bf{\theta}, \bf{\alpha}) P(\bf{\theta}|\it{D}_{t-1},\bf{\alpha})}{P(\it{d}_t| \it{D}_{t-1}, \bf{\alpha})} $$

where $\it{D}_t = \{\it{d}_t, \it{d}_{t-1}, ..., \it{d}_0\} = \{\it{d}_t, \it{D}_{t-1}\} $ represents the dataset indexed by the time $t$ of arrival of new information, being $\it{d}_t$ the data acquired at time $t$.

### Bayesian prediction

After observing some data and updating the probability distribution of the parameters of the model, the model can be used to perform inferences in supervised and unsupervised problems. The peculiarity of the Bayesian Machine Learning paradigm is that we don't have a single predictive model, but a family of them parametrized by $\bf{\theta}$. By learning we aim to narrow down which of the possible models within this family explain better the observed data. But in contrast to classical statistics, we don't need to narrow our choice to one of these models (like the most likely one), but we use the whole posterior distribution over parameters to improve predictions.

In the supervised machine learning problem, this translates in the following predictive distribution for the target: 

$$p(t|{\bf x}, {\it D}) = \int d \theta p(t|{\bf x}, {\it D}, \theta) p(\theta|{\it D})$$

Similarly, in the unsupervised machine learning problem, the distribution of the target data given observations is calculated as:

$$p({\bf x}| {\it D}) = \int d \theta p({\bf x}| {\it D}, \theta) p({\bf \theta}|{\it D})$$

These integrals are typically difficult to solve, except for some particular choices for the family of distributions. In case the integrals are intractable, one can resort either to numerical approximations or analytical ones. 

Among the analytical approximations, the most simple one is using the MAP (**Maximum a Posteriori**) solution, which as discussed in the previous section means calculating the most likely value of the parameters using the posterior distribution:

$$\theta_{MAP} = {\bf argmax}_{\theta}  p(\theta | {\it D})$$

Then we do the approximation:

$$p(\theta | {\it D}) \simeq \delta (\theta - \theta_{MAP})$$

and therefore:

$$p(t|{\bf x}, {\it D}) = p(t|{\bf x}, \theta_{MAP})$$

$$p({\bf x}, {\it D}) = p({\bf x}| \theta_{MAP})$$

An improvement upon this approximation is using the Laplace approximation for the posterior, which essentially consists on approximating the posterior using a second order Taylor series around the MAP estimator. Instead of dealing, though, directly with the posterior, it is better to work with its logarithm $L$. For simplicity, let us consider the case of a single parameter to estimate:

$$L = \log p(\theta | {\it D}) \simeq L(\theta_{MAP}) + \frac{1}{2} \frac{d^2 L}{d\theta^2} \bigg|_{\theta_{MAP}} (\theta - \theta_{MAP})^2$$

where the first order term is zero since we are expanding around the maximum, and the second derivative is negative. The Laplace approximation for the posterior then reads:

$$ p(\theta | {\it D}) \simeq A \exp \left[ \frac{1}{2} \frac{d^2 L}{d\theta^2} \bigg|_{\theta_{MAP}} (\theta - \theta_{MAP})^2 \right] $$

which is a Gaussian distribution. The predictive distribution in this case cannot be derived generally, it will depend on the shape of the likelihood function. 

Notice that in both approximations we are assuming that we are dealing with uni-modal distribution. In case of multi-modal distributions, these approximations no longer approximate well the posterior, and other techniques must be used.

### Example: coin toss experiment

Let us come back to our previous example of estimating the probability of a coin toss resulting in heads or tails. By using a Beta conjugate prior to the likelihood, the posterior had a closed-form which is an updated Beta distribution: 

$$f(p|D_N) = \frac{1}{B(\alpha + n_H, \beta + N - n_H)} p^{\alpha + n_H-1} (1-p)^{\beta + N - n_H -1} $$

With the information available so far, we want to predict the result of the next coin toss. The predictive distribution reads:

$$P(t_{N+1} = H| D_N) = \int dp P(t_{N+1} = H | p, D_N) f(p |D_N) = \int dp p f(p |D_N) \\ = \int dp \frac{1}{B(\alpha + n_H, \beta + N - n_H)} p^{\alpha + n_H} (1-p)^{\beta + N - n_H -1}  = \frac{ \alpha + n_H} {\alpha + \beta + N}$$

which in this case is the mean of the Beta distribution. Notice that this is not the same result that we would obtain in classical statistics using maximum likelihood even if we had a uniform prior ($\alpha = \beta = 1$), since the mean and the mode of the Beta distribution don't coincide, the mode being $\frac{\alpha - 1}{\alpha + \beta - 2}$ for $\beta > 1$

In this case, due to the choice of a conjugate prior, we have a closed-form for the posterior and the predictive distribution can also be analytically calculated. However, let us assume this is not possible and use the Laplace approximation to obtain the predictive distribution. The MAP estimator for the posterior is, by finding the maximum of the Beta distribution: 

$$p_{MAP} = \frac{n_H + \alpha -1}{N + \alpha + \beta - 2} $$

$$q_{MAP} \equiv 1 - p_{MAP} = \frac{ N - n_H + \beta -1}{N + \alpha + \beta - 2} $$

The second order derivative of the log-likelihood evaluated at the maximum MAP then reads:

$$\frac{d^2 L}{dp^2} \bigg|_{p_{MAP}} = - \frac{N + \alpha + \beta - 2}{p_{MAP} q_{MAP}}$$

The posterior distribution is therefore approximated by the following Gaussian distribution:

$$f(p | {\it D}) \simeq N(p_{MAP}, \sqrt{\frac{p_{MAP} q_{MAP}}{N + \alpha + \beta - 2}})$$

The predictive distribution is now easy to evaluate since it is just the mean of a Gaussian:

$$P(t_{N+1} = H| D_N) \simeq p_{MAP} = \frac{n_H + \alpha -1}{N + \alpha + \beta - 2}$$

The result differs slightly from the exact one, but for $N, n_H >> 1$ and / or $\alpha, \beta >> 1$ they converge, as it is actually expected since in this regime the Beta distribution has the Gaussian distribution as a limit, as discussed in the previous section.

We can test the validity of this result numerically by plotting the actual posterior and the Laplace approximation, for different numbers of observations. The following figure compares the two for a prior $\alpha = \beta = 2$ and the same simulated sequence used in the previous section:

```{figure} figures/BML_laplace_approximation.png
:name: fig:BML_laplace_approximation
:width: 8in
Exact Beta posterior (solid) and Laplace Gaussian approximation (dashed) for the coin toss experiment with prior $\alpha = \beta = 2$ and true $p_H = 0.3$, for increasing numbers of observations. The approximation improves markedly as $N$ grows and the posterior becomes more symmetric and concentrated.
```

As the figure illustrates, the Laplace approximation is poor with very few observations, when the posterior is still skewed and far from Gaussian. It improves steadily as more data arrives and the Beta posterior becomes more symmetric. Note also that both the exact prediction ($p_{MAP}$ for the Laplace case, $\bar{p}_H$ for the exact) and the approximation converge to the true value, consistent with the analysis above.

### Bayesian model selection

When it comes to comparing competing models or tuning hyperparameters, Bayesian Machine Learning differs fundamentally from other approaches. As noted by MacKay {cite:p}`mackay2003information`, the Bayesian approach has several key practical advantages: no held-out validation set is needed (all training data is used for both fitting and comparison), regularization constants can be optimised simultaneously with model parameters, the objective function is not noisy in contrast to cross-validation, and its gradient with respect to hyperparameters can be evaluated.

The mechanism is the following. Given two alternative models $H_1$ and $H_2$, Bayes' theorem gives:

$$P(H_i \mid D) = \frac{P(D \mid H_i)\, P(H_i)}{P(D)}$$

Taking the ratio of posteriors, and assuming equal prior probabilities $P(H_1) = P(H_2)$, the normalization $P(D)$ cancels:

$$\frac{P(H_1 \mid D)}{P(H_2 \mid D)} = \frac{P(D \mid H_1)}{P(D \mid H_2)} \equiv BF_{1,2}(D)$$

This ratio of *evidences* is called the **Bayes factor** $BF_{1,2}$. The evidence $P(D \mid H_i)$ is the normalizing constant of the posterior over the parameters of model $i$:

$$P(\boldsymbol{\theta} \mid D, H_i) = \frac{P(D \mid \boldsymbol{\theta}, H_i)\, P(\boldsymbol{\theta} \mid H_i)}{P(D \mid H_i)}$$

Computing evidences is hard in general, but the Laplace approximation leads to the **Bayesian Information Criterion (BIC)**:

$$BIC(H_i) \equiv \log L_i(\theta_{MAP,i}) - \frac{d_i}{2} \log N$$

where $d_i$ is the number of parameters in model $i$ and $N$ the number of observations. The log Bayes factor is then approximated as:

$$\log BF_{1,2}(D) \simeq BIC(H_1) - BIC(H_2)$$

This reveals the key property of Bayesian model selection: it naturally encodes the **bias-complexity tradeoff**. A higher-dimensional model ($d_i$ larger) pays a larger log-$N$ penalty, even if it achieves a higher likelihood, unless the improvement in log-likelihood justifies the extra complexity. The BIC (and the related Akaike Information Criterion, AIC) is used heuristically in classical Machine Learning to guard against overfitting; here it arises as a direct consequence of comparing posterior model probabilities. Following the Jeffreys scale, a Bayes factor above 10 is considered *strong evidence* for the favoured model, and below $1/10$ strong evidence against it.

#### Example: single coin vs two alternating coins

To illustrate model selection in action, we revisit the coin toss experiment and ask: were all observations generated by a single coin ($H_1$) or by two coins tossed alternately ($H_2$)? Assuming a Beta prior $\text{Beta}(\alpha, \beta)$ on each coin's probability, the evidences can be computed analytically using the conjugacy property:

$$P(D \mid H_1) = \frac{B(\alpha + N, \beta + N - n_H)}{B(\alpha, \beta)}$$

$$P(D \mid H_2) = \frac{B(\alpha + N_{\text{odd}},\, \beta + N_{\text{odd}} - n_{H,\text{odd}})\; B(\alpha + N_{\text{even}},\, \beta + N_{\text{even}} - n_{H,\text{even}})}{B(\alpha, \beta)^2}$$

where $N_{\text{odd}}, N_{\text{even}}$ are the numbers of odd- and even-indexed tosses and $n_{H,\text{odd}}, n_{H,\text{even}}$ the corresponding head counts. The Bayes factor is:

$$BF_{1,2}(D) = \frac{B(\alpha + N,\, \beta + N - n_H)\; B(\alpha, \beta)}{B(\alpha + N_{\text{odd}},\, \beta + N_{\text{odd}} - n_{H,\text{odd}})\; B(\alpha + N_{\text{even}},\, \beta + N_{\text{even}} - n_{H,\text{even}})}$$

When data are generated by a single coin ($p = 0.3$), the Bayes factor grows steadily above 1 as more observations confirm the simpler model, as shown in the following figure. In this case there is no complexity-fitness tradeoff favoring $H_2$ since the true generating model is the simpler one.

```{figure} figures/BML_bayes_factor_h1.png
:name: fig:BML_bayes_factor_h1
:width: 8in
Bayes factor $BF_{1,2}$ as a function of the number of observations when data are generated by a single coin ($H_1$, $p = 0.3$). Both the exact value and the BIC approximation grow well above the strong-evidence threshold of 10, correctly supporting $H_1$.
```

When the data instead come from two alternating coins ($p_1 = 0.3$, $p_2 = 0.7$), the Bayes factor first exceeds 1 (reflecting the parsimony advantage of $H_1$ with little data), but then collapses as the growing evidence for two different bias levels overwhelmingly favors $H_2$:

```{figure} figures/BML_bayes_factor_h2.png
:name: fig:BML_bayes_factor_h2
:width: 8in
Bayes factor $BF_{1,2}$ when data are generated by two alternating coins ($H_2$, $p_1 = 0.3$, $p_2 = 0.7$). With few observations $H_1$ is initially preferred for its lower complexity; with more data the evidence for $H_2$ becomes overwhelming, pushing $BF_{1,2}$ well below the strong-evidence threshold of $0.1$.
```

This interplay between parsimony and fit is the hallmark of proper Bayesian model selection, and stands in contrast to pure likelihood-based comparisons that would always favour the more complex model.

## Bayesian Linear Regression

The linear regression model is one of the most widely used in Machine Learning and statistics, owing to its simplicity, interpretability, and well-understood theoretical properties. In this section we revisit it from a Bayesian perspective.

### Linear Regression Model

As its name states, this is a regression model (the target is a continuous variable, possibly a vector) where the relationship between the inputs $x_i$ and the target $y$ is linear. The model allows for a degree of misfitting between observations and the linear relationship by adding a noise term $\epsilon$:

$$y = a + \sum_i b_i x_i + \epsilon, \quad \epsilon \sim \mathcal{N}(0, \sigma^2)$$

where $a$ is a constant (the intercept) and $b_i$ are regression coefficients. For simplicity, we analyse the case where the output is one-dimensional and absorb the intercept by extending the feature vector with a constant feature. The likelihood of the data is then:

$$P(D \mid \{b_i\}, \sigma) = \prod_n \frac{1}{\sqrt{2\pi\sigma^2}}\, e^{-\frac{1}{2\sigma^2}(y_n - \sum_i b_i x_{i,n})^2}$$

Working with the negative log-likelihood:

$$-\log P(D \mid \{b_i\}, \sigma) = \frac{1}{2\sigma^2} \sum_n \left(y_n - \sum_i b_i x_{i,n}\right)^2 + \frac{N}{2} \log(2\pi\sigma^2)$$

Maximising the likelihood with respect to the regression coefficients is equivalent to minimising the mean squared error (MSE). The maximum likelihood (ML) estimators are:

$$\vec{\beta} = (X^t X)^{-1} X^t \vec{y}, \quad \hat{\sigma}^2 = \frac{1}{N}\sum_n (y_n - \hat{y}_n)^2$$

where $X$ is the matrix of feature observations. In the Machine Learning literature, two popular extensions address the risk of overfitting. **Ridge regression** adds a quadratic penalty on the coefficients:

$$ROF = \frac{1}{N}\sum_n \left(y_n - \sum_i b_i x_{i,n}\right)^2 + \lambda \sum_i b_i^2$$

which shrinks all coefficients towards zero while keeping them non-zero. **Lasso regression** uses instead a linear (absolute-value) penalty:

$$LOF = \frac{1}{N}\sum_n \left(y_n - \sum_i b_i x_{i,n}\right)^2 + \lambda \sum_i |b_i|$$

The $\ell_1$ penalty has the distinctive property that above a critical value of $\lambda$ the optimal solution sets the coefficients of the least relevant features to exactly zero, thereby performing automatic feature selection.

The following two figures illustrate these regularization paths on a synthetic dataset with $N=1000$ observations, 20 features of which only 10 are informative.

```{figure} figures/BLR_ridge_path.png
:name: fig:BLR_ridge_path
:width: 8in
Ridge regression coefficients as a function of the regularization strength $\lambda$. As $\lambda$ increases all coefficients are progressively suppressed but remain non-zero.
```

```{figure} figures/BLR_lasso_path.png
:name: fig:BLR_lasso_path
:width: 8in
Lasso regression coefficients as a function of the regularization strength $\lambda$. In contrast to Ridge, the Lasso sets the coefficients of the irrelevant features to exactly zero beyond a critical regularization strength, performing implicit feature selection.
```

(blr-section)=
### Bayesian Linear Regression Model

Bayesian linear regression treats the coefficients $\mathbf{b}$ (and possibly the noise variance $\sigma^2$) as random variables whose distribution is updated as new data arrive. Rather than returning a single point estimate, the Bayesian framework yields a full posterior distribution:

$$p(\mathbf{b}, \sigma^2 \mid D)$$

**Choice of prior.** Since the likelihood of the linear regression model is Gaussian, a Gaussian prior on the coefficients is the natural conjugate choice when $\sigma^2$ is known:

$$p(\mathbf{b}) \sim \mathcal{N}(\mathbf{b}_0, V_0)$$

After observing data $D = \{X, \mathbf{y}\}$, Bayes's theorem gives a posterior that is also Gaussian:

$$p(\mathbf{b} \mid X, \mathbf{y}, \sigma^2) \sim \mathcal{N}(\mathbf{b}_N, V_N)$$

$$\mathbf{b}_N = V_N V_0^{-1} \mathbf{b}_0 + \frac{1}{\sigma^2} V_N X^t \mathbf{y}$$

$$V_N = \sigma^2 (\sigma^2 V_0^{-1} + X^t X)^{-1}$$

Choosing a zero-mean prior $\mathbf{b}_0 = \mathbf{0}$ and $V_0 = \tau^2 I$, the MAP estimate of the weights becomes:

$$\mathbf{b}_N = \left(\frac{\sigma^2}{\tau^2} I + X^t X\right)^{-1} X^t \mathbf{y}$$

which is precisely the Ridge estimator with $\lambda = \sigma^2 / \tau^2$, since the mean and the mode of a Gaussian coincide. This formalises within the Bayesian framework a technique that was originally introduced as a heuristic. Similarly, a Laplace prior on the coefficients yields a MAP estimator equal to the Lasso estimator with $\lambda = 2\tau\sigma^2$.

When $\sigma^2$ is also unknown, the conjugate prior is the Normal-Inverse-Gamma (NIG) distribution:

$$p(\mathbf{b}, \sigma^2) = \text{NIG}(\mathbf{b}, \sigma^2 \mid \mathbf{b}_0, V_0, \alpha_0, \beta_0) \equiv \mathcal{N}(\mathbf{b} \mid \mathbf{b}_0, \sigma^2 V_0)\; \text{IG}(\sigma^2 \mid \alpha_0, \beta_0)$$

where $\text{IG}$ is the Inverse-Gamma distribution:

$$\text{IG}(\sigma^2 \mid \alpha_0, \beta_0) = \frac{\beta_0^{\alpha_0}}{\Gamma(\alpha_0)} \left(\frac{1}{\sigma^2}\right)^{\alpha_0+1} \exp\!\left(-\frac{\beta_0}{\sigma^2}\right)$$

The posterior is again NIG with updated parameters:

$$\mathbf{b}_N = V_N (V_0^{-1} \mathbf{b}_0 + X^t \mathbf{y}), \quad V_N = (V_0^{-1} + X^t X)^{-1}$$

$$\alpha_N = \alpha_0 + n/2, \quad \beta_N = \beta_0 + \frac{1}{2}\!\left(\mathbf{b}_0^t V_0^{-1} \mathbf{b}_0 - \mathbf{b}_N^t V_N^{-1} \mathbf{b}_N\right)$$

The marginal posteriors, obtained by integrating out the other parameter, are:

$$p(\sigma^2 \mid D) = \text{IG}(\alpha_N, \beta_N), \quad p(\mathbf{b} \mid D) = T\!\left(\mathbf{b}_N,\; \frac{\beta_N}{\alpha_N} V_N,\; 2\alpha_N\right)$$

where $T$ denotes the Student-$t$ distribution. Comparing the marginal for $\sigma^2$ with the least-squares estimator, we can identify $\alpha_N$ as an effective (half) number of observations and $\beta_N$ as a prior-corrected sum of squared residuals.

### Predictive Distribution

Prediction in the Bayesian framework integrates out the parameters using the posterior distribution. When $\sigma^2$ is known, integrating over the Gaussian posterior on $\mathbf{b}$ gives a Gaussian predictive distribution for a new feature vector $\mathbf{x}$:

$$p(y \mid \mathbf{x}, D, \sigma^2) = \int \mathcal{N}(y \mid \mathbf{x}^t \mathbf{b}, \sigma^2)\; \mathcal{N}(\mathbf{b} \mid \mathbf{b}_N, V_N)\; d\mathbf{b} = \mathcal{N}\!\left(y \mid \mathbf{b}_N^t \mathbf{x},\; \sigma_N^2(\mathbf{x})\right)$$

$$\sigma_N^2(\mathbf{x}) = \sigma^2 + \mathbf{x}^t V_N \mathbf{x}$$

The predictive variance has two additive contributions: the irreducible measurement noise $\sigma^2$, and the parameter uncertainty $\mathbf{x}^t V_N \mathbf{x}$, which is larger for inputs far from the training data. When $\sigma^2$ is also inferred from data, the predictive distribution becomes a Student-$t$:

$$p(y \mid \mathbf{x}, D) = T\!\left(y \;\Big|\; \mathbf{b}_N^t \mathbf{x},\; \frac{\beta_N}{\alpha_N}(1 + \mathbf{x}^t V_N \mathbf{x}),\; 2\alpha_N\right)$$

### Numerical Example

To visualise the Bayesian updates, we fit the NIG conjugate model incrementally on a one-feature synthetic dataset and sample ten regression lines from the posterior at each stage. With only a few observations the posterior is broad and many different regression lines are compatible with the data. As more data arrives, the posterior concentrates and all sampled lines converge towards a single one:

```{figure} figures/BLR_posterior_samples.png
:name: fig:BLR_posterior_samples
:width: 8in
Ten regression lines sampled from the posterior of a Bayesian linear regression model for increasing numbers of training observations ($N = 100$ to $N = 900$). With few data points the posterior is broad and the sampled lines are widely scattered; as $N$ grows they converge to a single estimate.
```

### Connection to Gaussian Processes

We have seen that when $\sigma^2$ is known and the prior on the coefficients is Gaussian, the posterior predictive distribution is a multivariate Gaussian. This can be recast by viewing the linear regression model as defining a family of random variables indexed by the inputs:

$$f(\mathbf{x}_i) = \mathbf{b}^t \mathbf{x}_i + \epsilon$$

Any finite collection of such variables follows a multivariate Gaussian distribution with:

$$E[f(\mathbf{x}_i) \mid D] = \mathbf{b}_N^t \mathbf{x}_i, \quad \text{cov}(f(\mathbf{x}_i), f(\mathbf{x}_j) \mid D) = (V_N)_{ij}\, x_i x_j + \sigma^2$$

This is a specific instance of a **Gaussian process**, that is, a collection of (potentially infinitely many) random variables such that the joint distribution of any finite subset is multivariate Gaussian:

$$f(x) \sim \mathcal{GP}(\boldsymbol{\mu}(x),\, k(x, x'))$$

where $k(x, x')$ is called the kernel function. For Bayesian linear regression, the kernel takes the form:

$$k(x, x') = \sigma^2 + x^t V_N x'$$

Replacing the linear model with a non-linear feature map $\boldsymbol{\phi}(\mathbf{x})$ generalises this kernel to:

$$k(x, x') = \sigma^2 + \boldsymbol{\phi}(\mathbf{x})^t V_N \boldsymbol{\phi}(\mathbf{x}')$$

In modern Gaussian process modelling, the kernel is specified directly (encoding prior beliefs about the smoothness and structure of the function to be learnt) rather than derived from a basis expansion. A widely-used choice is the Radial Basis Function (RBF) kernel:

$$k(x, x') = \exp\!\left(-\gamma \| x - x' \|^2\right)$$

where $\gamma$ is a hyperparameter. Many classical stochastic processes are Gaussian processes with specific kernel functions: the Wiener process, the Ornstein–Uhlenbeck process, and the Brownian Bridge are notable examples. For a thorough treatment of Gaussian processes for Machine Learning, the classical reference is {cite:p}`rasmussen2006gaussian`.

## Probabilistic Graphical Models

Probabilistic graphical modelling is a branch of probabilistic modelling that exploits the mathematical and visual properties of graphs to simplify the tasks of sampling, inference, and parameter learning in models of the joint distribution of a set of random variables. Graphs allow us to introduce prior domain knowledge about the dependency structure of the variables, and when their structure is exploited it can dramatically simplify otherwise intractable calculations. The graph construction is in general a task for the researcher, though data can be used to falsify a proposed structure, and algorithms to infer structure from data are an active research area {cite:p}`koller2009probabilistic`.

### Graph Theory

Mathematically, a graph is a pair $G = (V, E)$ of vertices $V$ (nodes) and edges $E$ connecting them. Edges can be **directed** (arrows, representing causal or one-way relationships) or **undirected** (plain lines, representing symmetric dependencies or correlations). Directed graphs with no cycles are called **Directed Acyclic Graphs (DAGs)** and are the building block of Bayesian Networks. Edges can also carry weights representing the strength of the relationship.

A typical example of an undirected graph in financial markets is a representation of correlations between stock price returns. We use the IBEX 35 as an example: nodes are ten constituent stocks, and an edge is drawn between two stocks if their daily return correlation is statistically significant at the 1% level (F-test). The result is shown below:

```{figure} figures/PGM_ibex35_correlation.png
:name: fig:PGM_ibex35_correlation
:width: 8in
Undirected correlation graph of ten IBEX 35 constituent stocks, based on one year of daily return data. An edge is drawn between two stocks when their correlation is statistically significant at the 1% level.
```

The high degree of connectivity reflects the common exposure of IBEX 35 companies to Spanish and European macroeconomic conditions. We can complement this picture with a directed causal model that hypothesises that returns are driven by a Spanish macro factor and sector-specific factors (banking, construction, travel, energy):

```{figure} figures/PGM_ibex35_causal.png
:name: fig:PGM_ibex35_causal
:width: 8in
Directed causal graph for the same IBEX 35 stocks, with macro and sector factors as common parents. This DAG encodes the hypothesis that stock returns are driven by a Spanish macro factor and sector-specific effects.
```

### Markov Random Fields

The first family of probabilistic graphical models is **Markov Random Fields** (MRFs), also called undirected graphical models. Edges represent close dependencies between random variables, and the joint probability distribution factorises over the *maximum cliques* of the graph. A clique is a subset of nodes in which every pair of nodes is connected by an edge; a maximum clique is a clique that is not a subset of any larger clique. The factorisation reads:

$$P(\mathbf{x}) = \frac{1}{Z} \prod_{c \in \mathcal{C}_m} \phi(c)$$

where $\mathcal{C}_m$ is the set of all maximum cliques, $\phi(c)$ is a non-negative potential function (not necessarily normalised), and $Z$ is a normalisation constant. The figure below shows a simple six-node undirected graph whose three maximum cliques are $\{0,1,2\}$, $\{2,3\}$, and $\{3,4,5\}$. The joint distribution factorises as:

$$P(x_0, \ldots, x_5) = \frac{1}{Z}\, \phi_1(x_0, x_1, x_2)\, \phi_2(x_2, x_3)\, \phi_3(x_3, x_4, x_5)$$

```{figure} figures/PGM_mrf_example.png
:name: fig:PGM_mrf_example
:width: 6in
A six-node undirected graph with three maximum cliques $\{0,1,2\}$, $\{2,3\}$, and $\{3,4,5\}$. The joint probability distribution factorises into one potential function per maximum clique.
```

In the IBEX 35 correlation example, the clique structure of the empirical correlation graph determines how the joint distribution of daily returns can be factorised, reducing the number of free parameters relative to a fully unconstrained multivariate Gaussian. Such a factorised representation can improve the robustness of covariance estimation, support Monte Carlo sampling for scenario generation, or enable conditional inference such as computing expected returns for one stock given a known return for another.

### Bayesian Networks

The second family are **Bayesian Networks** (BNs), built upon DAGs. Nodes represent random variables and directed edges represent conditional distributions: for an edge $X \rightarrow Y$, the edge encodes $P(Y|X)$. The set of nodes with directed edges pointing into a given node $x_i$ are its *parents*, denoted $\text{Pa}(x_i)$. The joint probability distribution factorises as:

$$P(\mathbf{x}) = \prod_{i=1}^{N} P\!\left(x_i \mid \text{Pa}(x_i)\right)$$

As a concrete example, consider demand-driven pricing. Historical observations consist of prices $p$, demands $d$, and a client wealth proxy $W$ (e.g. a segment indicator). Demand is naturally driven by both price and wealth; additionally, the observed pricing policy may itself be influenced by the wealth of the client base, introducing an arrow $W \rightarrow p$. The resulting Bayesian Network and its joint factorisation are:

$$P(d, p, W) = P(d \mid p, W)\, P(p \mid W)\, P(W)$$

```{figure} figures/PGM_bn_pricing.png
:name: fig:PGM_bn_pricing
:width: 5in
Bayesian Network for demand-driven pricing. Demand $d$ is influenced by price $p$ and client wealth $W$; the observed pricing policy is also influenced by $W$, making it a confounder.
```

#### Rules of Conditional Independence: d-Separation

A key benefit of the Bayesian Network structure is the ability to read off conditional independence relationships directly from the graph without specifying the distributions. Two nodes are *d-separated* given a conditioning set $Z$ if every path connecting them is blocked. Three structural patterns govern blocking:

1. **Chain** $A \rightarrow C \rightarrow B$: when $C \in Z$, the path is blocked and $A \perp B \mid Z$.

2. **Confounder** $A \leftarrow C \rightarrow B$: when $C \notin Z$, $A$ and $B$ are d-connected (the common cause induces correlation). Conditioning on $C$ blocks the path and renders $A \perp B \mid Z$.

3. **Collider** $A \rightarrow C \leftarrow B$: when $C \notin Z$, the path is blocked and $A \perp B$. Conditioning on $C$ *opens* the path, making $A$ and $B$ d-connected (a non-intuitive effect: knowing the common effect induces a dependency between its causes).

The figure below illustrates the first two cases:

```{figure} figures/PGM_dsep.png
:name: fig:PGM_dsep
:width: 8in
Two d-separation examples. Left: in a directed chain, conditioning on an intermediate node (grey) blocks the path and d-separates the endpoints. Right: a confounder (temperature, grey) creates a spurious correlation between ice-cream sales and crime rate; conditioning on it blocks the indirect path.
```

These independence rules are important for pricing analysis. The quantity of interest for optimal pricing is $P(d|p,W)$ for each wealth segment, not the raw conditional $P(d|p)$. The latter mixes the direct price effect with the indirect effect mediated by the confounder $W$. The true demand curve (marginalised over segments) is:

$$P(d \mid p) = \sum_i P(d \mid p, W_i)\, P(W_i)$$

This differs from the naive application of the law of total probability, which would use $P(W_i|p)$ rather than $P(W_i)$, conflating the pricing policy with the structural price elasticity.

The d-separation rules discussed above are also the foundation of *causal inference*, which extends probabilistic graphical models to reason about the effect of active interventions rather than passive observations. This is a rich topic with important applications throughout the book, from demand modelling and pricing to strategy evaluation, and is covered in depth in the dedicated chapter {ref}`intro_causal`.

## Latent variable models

So far we have been working with probabilistic models where all variables are observable. Latent variable models are probabilistic models where some of the variables cannot be measured or can only be partially measured, i.e. there is missing data in some of the records of the dataset. 

In both cases, formally we define latent models as a probability distribution over two sets of variables:

$$p({\rm x}, {\rm z}| \theta)$$

where ${\rm x}$ are the set of observable variables and ${\rm z}$ the latent ones. $\theta$ are the parameters of the probability distribution, which we state explicitly for convenience later. 

### Partially observable latent variable models

As mentioned above, in this case we are dealing with a problem of missing data, where some of the data points of a set of variables have not been recorded for potentially various reasons. Rubin {cite:p}`little2019statistical` distinguishes between tree different situations regarding the generative model (i.e. the full joint probability distribution) for missing data:

* Missing Completely at Random (MCAR): there is no pattern in the missing data. The missing data is uncorrelated with observed and unobserved data. For instance, if some trades in a booking database are missing due to corruption of the physical support. 

* Missing at Random (MAR): in this case there is pattern in the missing data that can be explained using observed data. Coming back to the example of a trades database, if the missing data is due to a particular sales person that tends to forget to register a voice operation in the systems

* Missing Not at Random (MNAR): in this case there is also a pattern in the missing data, but can only be explained using unobserved data (e.g. full latent variables). In the example of the booking database, if the issue comes from a certain sales person as in MAR, but the booking database does not record in any case the sales person identity. 

The use of probabilistic methods for missing data is called multiple imputation and is described extensively in {cite:p}`little2019statistical`. The idea is essentially to estimate the model from the observed data using the techniques we will explore below in this section, and use it as a generative model for the unobserved variables, namely computing: 

$$p({\rm x_{missing}} | {\rm x_{observed}}, \theta)$$

Imputation of missing data can then be done using some statistic of the distribution like the mean or the median, or generating random samples from the distribution. 

Multiple imputation works well for MCAR and reasonably (with some negligible bias) for MAR. The case of MNAR is more complicated, and can only be properly dealt with by introducing full latent variables that properly capture the MNAR mechanism, which is difficult if there is not a prior knowledge of the missing data mechanism. 

### Full latent variable models

In this case, there are not available observations of the latent variables. Models with full latent variables are closely related to probabilistic graphical models, since in many situations latent variables are introduced as prior knowledge in the structure of a model about a certain process, particularly when trying to model causal relationships. For instance, a model of two variables that are correlated but we believe not to be directly causally related, can be naturally extended by introducing a latent variable, a confounder, that influences both. 

We can distinguish between two practical cases where latent variable models naturally emerge:

* On the one hand, in problems where we know of the existence of a relevant variable, but it has not been observed and recorded in the data gathering process. An example, for instance, in the problem of demand estimation where only trades are observed, are the total interests or requests from clients to trade, that only in a fraction of cases (the hit & miss) generate a trade. 

* On the other hand, a latent variable can be an abstraction that cannot be directly measured but it might represent a common influence or effective factor. 
  * One example is that of a market regime, which is modelled as a categorical variable with a set of states (e.g. high volatility and low volatility), and influences the price returns. Hidden Markov Models are latent variable models frequently used to model the effect of so-called regime switch of the statistics of price returns. They are typically applied as signal generators that alert of changes in market behavior.
  * Another example is the concept of mid or fair price. In real markets price information comes from trades, RfQs, limit order books, composite prices and so on. But the concept of mid / fair price of an instrument is unobservable. Kalman filters are typically used to infer the value of the mid-price from price informative observations. 


### Examples of Latent Variable Models

#### Gaussian Mixture Models (GMMs)

The Gaussian Mixture Model postulates that data observations $\vec{x}_n$, $n = 1, ..., N$ are generated by $K$ independent multivariate Gaussian distributions with unknown parameters $\vec{\mu}_k, \Sigma_k$. The membership of each data point to a particular Gaussian is determined by latent categorical random variables $z_n = {1, ..., K}$ with probabilities $\pi_k$. Gaussian Mixture models are used to model unobserved subpopulations or segments from a given population. The probability distribution is therefore given by:

$$p(\vec{x_n}) = \sum_{k=1}^K \pi_k {\mathcal N}(\vec{x_n}|\vec{\mu}_k, \Sigma_k)$$

which is a linear combination of Gaussian distributions, hence the name mixture of Gaussians. Mixture models are actually more general in that other distributions can be used to model the mixture components, namely a Binomial, Dirichlet, Poisson, Exponential, etc. 

As a graphical model, the so-called plate notation is usually employed to simplify the representation of the $N$ random variables $\vec{x_n}$ and their associated $K$ latent random variables $z_n$ categorizing their mixture component membership. The following figure represents the mode in plate notation:

```{figure} figures/gmm_model.png
:name: fig:gmm_model
:width: 3in
Gaussian Mixture Model in plate notation.
```

The joint probability distribution of the model, including the latent variables, is the following: 

$$P(\vec{x_n}, z_n) = \sum_{k=1}^K \pi_k^{\delta_{z_n,k}} {\mathcal N}(\vec{x_n}|\vec{\mu}_k, \Sigma_k)$$

where $\delta_{z_n,k}$ is an indicator function: $\delta_{z_n,k} = 1$ if  z$_n = k$, $0$ otherwise

Gaussian mixture models have plenty of real-life applications. The most popular probably is its use as a clustering technique, and actually the most popular clustering technique itself, K-Means, is a particular case of the Gaussian Mixture model for spherical distributions, $\Sigma_k = \epsilon I$, in the limit $\epsilon \rightarrow 0$, when it is calibrated using the Expectation Maximization (EM) algorithm (see section below).

Another interesting application is anomaly detection, particularly for one-dimensional data. If we have theoretical reasons to expect the distribution of data to be a Gaussian, we can use a mixture of two Gaussians
distributions with the same mean but different standard deviations to capture anomalies from *normality*: 

$$p(x_n) =  \pi_G {\mathcal N}(x_n|\mu, \sigma_G) + (1-\pi_G) {\mathcal N}(x_n|\mu, \sigma_B)$$

where $G$ and $B$ stand for good and bad, respectively, since the model is called the Good and Bad data model {cite:p}`SilviaBayesian`. After learning the parameters of the model using our data ($\pi_G$, $\mu$, $\sigma_G$, $\sigma_G$), and making by definition $\sigma_B \geq \sigma_G$, we classify as anomalies those points in the dataset that are more likely to have been generated by the "bad" data Gaussian. This is done by inferring the probability of being "bad data" using Bayes' theorem:

$$p(\text{bad}|x_n) = \frac{p(x_n|\text{bad}) p(\text{bad})}{p(x_n)} = \frac{ {\mathcal N}(x_n|\mu,\sigma_𝐵) (1-\pi_G)}{\pi_G  {\mathcal N}(x_n|\mu,\sigma_𝐺)+(1−\pi_G)  {\mathcal N}(x_n|\mu,\sigma_B)}$$

and classifying as "bad data" or anomalies those points whose probability exceeds a given threshold, typically 0.5. This anomaly detection model works surprisingly well highlighting anomalies in data that humans could also recognize visually, making it a good candidate for automating human-driven anomaly detections.

#### Hidden Markov Model (HMM)

A Hidden Markov Model explains a sequence of observations $x_1, ..., x_T$ as driven by a hidden variable (the state) $y_1, ..., y_T$ that has Markov dynamics:

$$P(y_{t+1}|y_t, ..., y_1) =  P(y_{t+1}|y_t)$$

where the latter is called the transition probability, which usually is assumed stationary in the model:

$$P(y_{t+s+1}|y_{t+s})=P(y_{t+1}|y_t)$$

The observations only depend on the state of the hidden variable at the observation time:

$$P(x_t|y_t, ..., y_1, x_{t-1}, ..., x_1) = P(x_t|y_t)$$

The joint probability distribution of the sequence therefore simplifies to:

$$P(x_1, ..., x_N, y_1, ..., y_N)=P(y_1) P(x_1|y_1)\Pi_{t=2}^T P(y_t|y_{t-1})P(x_t | y_t)$$

As a graphical model, the HMM has the following structure: 

```{figure} figures/hmm_model.png
:name: fig:hmm_model
:width: 4in
Graph representation of the Hidden Markov Model
```

The hidden (latent) and observed variables can be either discrete or continuous. In many applications of HMMs, the latent variable is discrete. In this case, learning and inference is more tractable for general distributions. An example in the financial markets is explaining price returns as generated from a Gaussian noise whose volatility depends on a discrete hidden state, which is interpreted as a market or volatility regime. 

A typical question when studying HMMs is to infer the most likely sequency of hidden states given a time-series of observations. There are specialized algorithms to do this task efficiently, the most popular one being the Viterbi algorithm {cite:p}`murphy2013machine`. For learning, a special case of the Expectation Maximization algorithms (EM) is used, called the Baum - Welch algorithm. 

#### The Kalman Filter

A Kalman filter is a particular instance of a filtering algorithm first proposed by Rudolf E. Kalman in 1960 in his seminal paper "A New Approach to Linear Filtering and Prediction Problems" {cite:p}`kalman1960`. It is a particular case of a Hidden Markov Model where both the hidden and observed variables are continuous and follow Gaussian distributions. In this simple case, inference and learning becomes tractable, making it a very efficient estimation algorithm. Actually, the term Kalman Filter applies rigorously to an estimation algorithm that takes a series of noisy observations and produces  estimations of the underlying variable by combining its previous estimate and the current observation. In order to be optimal, transition and observation noises have to be Gaussian.  

The model in its graphical form is the same as shown in the HMM, being a particular case of this one. Mathematically, and considering for generality a vector of observations and hidden states, it can be written as:

$$\vec{y}_{t+1} = \Phi \vec{y}_t + \vec{w}_t,  \vec{w}_t \sim {\mathcal N}(0, Q)$$

$$\vec{x}_t = H \vec{y}_t + \vec{v}_t, \vec{v}_t \sim {\mathcal N}(0, R)$$

The Kalman Filter is a recursive algorithm to estimate the hidden state value given observations, using two steps: the prediction and the update. First, using the best estimate at $t-1$, we predict the value of the hidden state at $t$ and its covariance $P$:

$$\vec{y}_{t|t-1} = \Phi \vec{y}_{t-1|t-1}$$

$$P_{t|t-1} = \Phi P_{t-1|t-1} \Phi^t + Q$$

where we use the suffix $\{t|t-1\}$ to distinguish between the optimal estimations and the underlying random variables. Then, given an observation at $t$, we update the estimation as:

$$\vec{y}_{t|t} = \vec{y}_{t|t-1} + K_t (\vec{x}_t - H\vec{y}_{t|t-1} ) = (I-K_t H) \vec{y}_{t|t-1} + K_t \vec{x}_t$$

$$P_{t|t} = (1-K_t H) P_{t|t-1} $$

$$K_t =  P_{t|t-1} H ( H P_{t|t-1} H^t + R)^{-1}$$

where $K_t$ is called the Kalman gain. It controls the impact of the observation on the final estimate: if $K_t = 0$, then the final estimation is purely the prediction, whereas for $K_t = I$, the estimation is fully determined by the observation. 

These so-called filtering equations can be derived using probability theory, computing the posterior distributions under the information available. For the predict step, this means computing:

$$P(\vec{y}_{t+1} | \vec{x}_{0:t})$$

 where $\vec{x}_{0:t}$ denotes observations up to $t$. For the update state, we compute:

$$P(\vec{y}_{t+1} | \vec{x}_{0:t+1})$$

i.e. now we include the observation at time $t+1$ to update the estimation of the latent variables. 

The filtering equations are central to Kalman filtering, as in most applications the goal is to estimate the most recent values of the latent variables given all available information up to the current time. However, there are situations where we may want to refine estimates of latent variables at earlier times by incorporating *all* available information, including observations collected after the time of interest. In such cases, the quantity of interest is  

$$P(\vec{y}_{t} \mid \vec{x}_{0:T})$$

where information up to time $T$ is taken into account. The equations derived for this inference are known as *smoothing equations*, since the refinement produces a smoother estimate of the latent variables across time. 

In the next subsection, we will derive both the filtering and the smoothing equations computing these probability distributions for a simple instance of the Kalman filter: the local level model.

Kalman filters have many applications in multiple domains. In financial markets, they can be used to combine different noisy observations of spot prices to infer a consistent estimate of a fair or mid price, to be used typically in the market-making of relatively illiquid instruments like bonds or some derivatives {cite:p}`sinclair2010option`. Another use case is to infer prices of instruments when markets are closed, which can be useful for hedging indexes that have components with different time zones. In reference {cite:p}`javaheri2003filtering`, they have been applied to the estimation of term structure models. And in the context of investment strategies, they have a relatively popular application to improve pairs trading strategies {cite:p}`chan2013algorithmic`. We will delve into some of these applications later in this book.

##### The local level model

A simple tractable model that illustrates well the general theory of the Kalman filter is the local level model, which despite its simplicity can have relevant applications, for instance in pricing. The model has the structure:

$$y_{t+1} = y_t + w_t, w_t \sim {\mathcal N}(0, \sigma_w^2)$$

$$x_t = y_t + v_t, v_t \sim {\mathcal N}(0, \sigma_v^2)$$


**Derivation of the forward filtering equations: predict and update**

The predict equation can be derived by computing the  distribution of $y_{t+1}$ conditional to the previous observations, which we denote $x_{0:t}$:

$$p(y_{t+1}|x_{0:t})$$

We can compute this probability by using the marginalization rule over the latent variable $y_t$:

$$p(y_{t+1}|x_{0:t}) = \int dy_t p(y_t|x_{0:t})p(y_{t+1}|y_t)$$

where we have exploited the graphical structure of the model to simplify $p(y_{t+1}|y_t, x_{0:t}) = p(y_{t+1}|y_t) = {\mathcal N}(y_{t+1}| y_t, \sigma_w^2)$, since $y_t$ is the only parent of $y_{t+1}$. The proof is based on induction: let us assume that $p(y_t|x_{0:t}) \sim {\mathcal N}(\hat{y}_{t|t}, \sigma_{t|t}^2)$, i.e. it is Gaussian with mean $\hat{y}_{t|t}$ and standard deviation $\sigma_{t|t}$. $p(y_{t+1}|x_{0:t})$ is therefore the result of the convolution of two Gaussian distributions, which is itself a Gaussian distribution with:

$$p(y_{t+1}|x_{0:t}) = {\mathcal N}(y_{t+1}|\hat{y}_{t|t}, \sigma_{t|t}^2 +\sigma_w^2)$$

This completes the derivation of the predict equations, given by: 

$$\hat{y}_{t+1|t} = \hat{y}_{t|t}$$

$$\sigma_{t+1|t}^2 = \sigma_{t|t}^2 +\sigma_w^2$$

where, as a reminder to the reader, we use the notation $t_1 | t_2$ to mean a variable at time $t_1$ conditional to information up to $t_2$. We have not yet, though, completed the induction proof, since we have not proven why $p(y_t|x_{0:t})$ follows a Gaussian distribution. 

This is directly linked to the derivation of the update equation, which corresponds to the following inference:

$$p(y_{t+1}|x_{0:t+1})$$

We can write $p(y_{t+1}|x_{0:t+1}) = p(y_{t+1}|x_{0:t}, x_{t+1})$ and apply Bayes' theorem on $x_{t+1}$:

$$p(y_{t+1}|x_{0:t+1}) = \frac{p(x_{t+1}|y_{t+1}) p(y_{t+1}|x_{0:t})}{p(x_{t+1}|x_{0:t})}$$

We readily recognize the probability distribution derived in the predict step:

$$p(y_{t+1}|x_{0:t}) = {\mathcal N}(y_{t+1}|\hat{y}_{t|t}, \sigma_{t|t}^2 +\sigma_w^2) \equiv {\mathcal N}(y_{t+1}|\hat{y}_{t+1|t}, \sigma_{t+1|t}^2)$$

Moreover, from the model definition we have:

$$p(x_{t+1}|y_{t+1}) = {\mathcal N}(x_{t+1}|y_{t+1}, \sigma_v^2)$$

This is the normalized product of two Gaussian density functions, which is also a Gaussian density function, since we can complete the square:

$$\frac{1}{2\sigma_{t+1|t}^2}(y_{t+1} - \hat{y}_{t+1|t})^2 + \frac{1}{2\sigma_v^2}(x_{t+1} - y_{t+1})^2 =
\frac{1}{2\sigma_{t+1|t+1}^2}(y_{t+1} - \hat{y}_{t+1|t+1})^2 + ... $$ 

where we have omitted terms that are constant with respect to $y_{t+1}$ and we have defined:

$$\hat{y}_{t+1|t+1} = \sigma_{t+1|t+1}^2 (\frac{\hat{y}_{t+1|t}}{\sigma_{t+1|t}^2} + \frac{x_{t+1}}{\sigma_v^2})$$


$$\sigma_{t+1|t+1}^2 = \frac{\sigma_v^2 \sigma_{t+1|t}^2}{\sigma_v^2 + \sigma_{t+1|t}^2}$$

If we introduce the Kalman gain as:

$$K_{t+1} =  \frac{\sigma_{t+1|t}^2}{\sigma_v^2 + \sigma_{t+1|t}^2} $$

we can write these equations as:

$$\hat{y}_{t+1|t+1} = \hat{y}_{t+1|t} + K_{t+1}(x_{t+1} - \hat{y}_{t+1|t})$$

$$ \sigma_{t+1|t+1}^2 =  (1 - K_{t+1} )\sigma_{t+1|t}^2$$

which are the update equations of the Kalman filter, corresponding to the mean and variance of $y_{t+1}$ conditional to observations up to $t+1$, which follows a Gaussian distribution:

$$p(y_{t+1}|x_{0:t+1}) = {\mathcal N}(y_{t+1}|\hat{y}_{t+1|t+1}, \sigma_{t+1|t+1}^2)$$

As a consequence, we have proven by induction that $p(y_t|x_{0:t})$ follows a Gaussian distribution, as long as the initial condition $p(y_0)$ is also Gaussian. 

**Derivation of the smoothing equations**

The derivation of the smoothing equations follows the same lines as the forward filtering equations. In this case, we are interested in computing:

$$p(y_t|x_{0:T})$$

i.e., we seek to infer the distribution of the latent variable at $0 \leq t \leq T$. We can exploit the structure of the graphical model to compute this expression by conditioning on $y_{t+1}$:

$$p(y_t|x_{0:T}) = \int d y_{t+1} p(y_t|y_{t+1}, x_{0:T}) p(y_{t+1}|x_{0:T}) = \int d y_{t+1} p(y_t|y_{t+1}, x_{0:t}) p(y_{t+1}|x_{0:T})$$

Where we have used, in the second step, the fact that conditioning on $y_{t+1}$ removes the dependence on $x_{t+1:T}$. 

We assume that we have already done the forward filter path, so we have computed the distributions $p(y_t|x_{0:t}) \sim {\mathcal N}(\hat{y}_{t|t}, \sigma^2_{t|t})$ and $p(y_{t+1}|x_{0:t}) \sim {\mathcal N}(\hat{y}_{t+1|t}, \sigma^2_{t+1|t})$. In particular, notice that for $t = T$, the filtering and smoothing inferences are the same, given by $p(y_{T}|x_{0:T})$. 

Therefore, we will derive the smoothing equations backwards starting from $p(y_{T}|x_{0:T}) \sim {\mathcal N}(\hat{y}_{T|T}, \sigma^2_{T|T})$ as the initial condition. The key idea is to assume that we already have computed:

$$p(y_{t+1}|x_{0:T}) \sim {\mathcal N}(\hat{y}_{t+1|T}, \sigma^2_{t+1|T})$$

and use it to compute $p(y_t|x_{0:T})$. This means to compute the previous integral which depends on $p(y_{t+1}|x_{0:T})$ which we have already computed, and $p(y_t|y_{t+1}, x_{0:t})$, which we need to derive. We use the standard trick of computing the join probability $p(y_t, y_{t+1}|x_{0:t})$. Since $y_{t+1} = y_t + w_t$, where $y_t$ and $w_t$ are uncorrelated, this is simply:

$$p(y_t, y_{t+1}|x_{0:t}) \sim {\mathcal N} \left( \left[ \begin{matrix} \hat{y}_{t|t} \\ \hat{y}_{t+1|t} \end{matrix} \right], \left[ \begin{matrix} \sigma^2_{t|t} & \sigma^2_{t|t} \\ \sigma^2_{t|t} & \sigma^2_{t+1|t} \end{matrix} \right] \right)$$

where we have used that $cov(y_t, y_{t+1}) = var(y_t)$ in this model. Now we can derive the conditional distribution using: 

$$p(y_t|y_{t+1}, x_{0:t}) = \frac{p(y_t, y_{t+1}|x_{0:t})}{p(y_{t+1}|x_{0:t})}$$

Computing this expression we get:

$$p(y_t|y_{t+1}, x_{0:t}) \sim {\mathcal N}\left( \hat{y}_{t|t}+ \frac{\sigma^2_{t|t}}{ \sigma^2_{t+1|t}}(y_t - \hat{y}_{t+1|t}), \sigma^2_{t|t}(1 - \frac{\sigma^2_{t|t}}{\sigma^2_{t+1|t}})\right)$$

Now we have the expression for the two probabilities involved in the calculation of $p(y_t|x_{0:T})$, which can be carried by completing the squares on $y_{t+1}$ and integrating it away. The final result is, unsurprisingly, a Gaussian distribution with the following backward iterative equations for the mean and variance, which conform the Rauch - Tung - Striebel smoothing equations:

$$\hat{y}_{t|T} = \hat{y}_{t|t} + \frac{\sigma^2_{t|t}}{ \sigma^2_{t+1|t}}\left(\hat{y}_{t+1|T} - \hat{y}_{t+1|t}\right)$$

$$\sigma^2_{t|T} = \sigma^2_{t|t} + (\frac{\sigma^2_{t|t}}{ \sigma^2_{t+1|t}})^2(\sigma^2_{t+1|T} - \sigma^2_{t+1|t})$$

As mentioned, we compute first the forward filtering equations until $T$, which are used to initialize the smoothing equations and proceed backwards. The smoothing equations provide a better estimation than the filtering ones, since they use the full information set up to $T$. This translates into smaller estimation variances. They cannot be used in an online context, though, which is where Kalman filters find a large number of applications. Their main application is parameter estimation, since they are required to compute the likelihood of the data when using maximum likelihood estimation. 

### Estimation of Latent Variable Models

Given observations and a latent variables model  typically represented as a probabilistic graphical model, we would like to estimate the parameters of the model. The difficulty, here, comes from the latent variables, for which we don't have observations. There are different ways to estimate parameters in this case, but we will focus on the most popular ones: maximum likelihood estimation (MLE) and expectation maximization (EM), which computes an approximation of the MLE solution. 

#### Maximum Likelihood Estimation (MLE)

The presence of latent variables does not preclude the use of MLE. Our goal is still to find the parameters that maximize the probability of the observations given the parameters (or likelihood). If we could observe the latent variables, that would mean maximizing the so-called (in the context of latent variable models) complete likelihood:

$$\Pi_{n=1}^N P({\rm x}_n, {\rm z}_n| \theta)$$

Since the latter are not observed, we need to integrate them out: 

$$\sum_{z_1, ..., z_N} \Pi_{n=1}^N P({\rm x}_n, {\rm z}_n| \theta)$$

where we have assumed discrete distributions for the latent variables. For continuous ones, the sums have to be replaced by integrals. The latter is called the incomplete likelihood. 

Whereas maximizing incomplete likelihoods with respect to the parameters is in theory possible, in practice it is usually a computationally expensive method. Therefore the need to develop more efficient estimation methods like Expectation Maximization.

#### Expectation Maximization (EM)

If we were to have observations of the latent variables, we could then maximize the complete likelihood and get maximum likelihood estimators for the parameters $\theta$. However, we don't have those observations and we need to maximize the incomplete likelihood, which is a harder problem.

The intuition behind the Expectation Maximization (EM) method lies in this idea of maximizing the complete likelihood. Since we don't have observations of the latent variables, EM seeks to maximize the incomplete likelihood breaking the problem in two easier steps:
* E-step: use observations and current best estimates of the parameters to infer values for the latent variables
* M-step: Plug these values into the complete likelihood and maximize it to get new estimations for the parameters
These steps are repeated until convergence.

Mathematically, EM does not guarantee to find a global optimum for the incomplete likelihood, but under certain general conditions it can be shown that the EM solution is a lower bound for the global maximum.

Let us now look at the algorithm in more detail. We start with the *E-step*. The best estimate for the hidden variables given the latest estimation of parameters $\theta^{(s)}$ and observations is given by the following conditional distribution:

$$P({\rm z}|\{{\rm x_n}\},\theta^{s})$$

It is called E-step because it computes the expectation of the complete (log)likelihood (the log to make it easier to compute) using this distribution, where the complete log-likelihood has yet unknown parameters $\theta$, which we denote:

$$Q(\theta|\theta^{(s)}) \equiv \mathbb{E}_s[\log \Pi^N_{n=1}P(x_n,z_n|\theta)] $$

$$=  \sum_n \sum_{z_n} P({\rm z_n}|{\rm x_n},\theta_{t})\log P(x_n,z_n|\theta) $$

where we have introduced the compact notation $\mathbb{E}_s[...] = \mathbb{E}[...|\{{\rm x_n}\},\theta^{(s)}]$. 

The *M-step* then maximizes this function with respect to $\theta$, which become $\theta^{(s+1)}$ in the iterative algorithm.

The sketch to prove that the EM solution is a lower bound of the maximum incomplete likelihood is relatively easy, so we do it in the follow. We start from the incomplete log-likelihood:

$$\log \Pi_{n=1}^N P({\rm x}_n| \theta) = \sum_{n=1}^N \log \sum_{z_n}  P({\rm x}_n, {\rm z}_n| \theta) = \sum_{n=1}^N  \log \sum_{z_n} q({\rm z_n}|{\rm x}_n) \frac{P({\rm x}_n, {\rm z}_n| \theta)}{q({\rm z_n}|{\rm x}_n)}$$

where $q(z_n|x_n)$ is so far a generic distribution. Now since $log$ is a concave function, we can use Jensen's inequality, whose general form is:

$$f(\sum_n \lambda_n x_n) \geq \sum_n \lambda_n f(x_n)$$

where $\lambda_n \geq 0$ and $\sum_n \lambda_n = 1$. Applied to our case, where $\lambda_n = q({\rm z_n}|{\rm x}_n)$:

$$\sum_{n=1}^N  \log \sum_{z_n} q({\rm z_n}|{\rm x}_n) \frac{P({\rm x}_n, {\rm z}_n| \theta)}{q({\rm z_n}|{\rm x}_n)} \geq \sum_{n=1}^N \sum_{z_n} q({\rm z_n}|{\rm x}_n) \log \frac{P({\rm x}_n, {\rm z}_n| \theta)}{q({\rm z_n}|{\rm x}_n)} \equiv F(q,\theta) $$

with $F(q,\theta)$ is called the free energy in analogy of Statistical Mechanics. The free energy is therefore a lower bound of the incomplete likelihood:

$$\log \Pi_{n=1}^N P({\rm x}_n| \theta)  \geq F(q,\theta) $$

If we maximized the free energy we are optimizing a lower bound of the incomplete likelihood, which is essentially what we claim EM does. EM maximizes the free energy using coordinate gradient ascent, i.e. iteratively optimizing $F$ in $q$ and $\theta$:

* E-step: $q_{s+1} = {\rm argmax}_q F(q, \theta^{(s)})$
* M-step: $\theta_{s+1} = {\rm argmax}_\theta F(q_{t+1}, \theta)$

To finish the proof, we only need to find the solution for the E-step. A simple proof consists in first noticing that the inequality also holds for $\theta = \theta^{(s)}$:

$$\log \Pi_{n=1}^N P({\rm x}_n| \theta^{(s)})  \geq F(q,\theta^{(s)}) $$

Now let us take $q_{s+1} = P(z_n | x_n, \theta^{(s)})$. Plugging it in into the free energy:

$$ \sum_{n=1}^N \sum_{z_n} P(z_n | x_n, \theta^{(s)}) \log \frac{P({\rm x}_n, {\rm z}_n| \theta^{(s)})}{P(z_n | x_n, \theta^{(s)})} $$

$$= \sum_{n=1}^N (\sum_{z_n} P(z_n | x_n, \theta^{(s)})) \log P({\rm x}_n | \theta^{(s)}) $$
$$= \sum_{n=1}^N \log P({\rm x}_n | \theta^{(s)}) = \log \Pi_{n=1}^N P({\rm x}_n| \theta^{(s)}) $$

which makes the inequality an equality, therefore maximizing the free energy!

For the M-step, we just need to substitute $q_{s+1}$ into the free energy:

$$ F(q_{s+1}, \theta) = \sum_{n=1}^N \sum_{z_n} P(z_n | x_n, \theta^{(s)}) \log \frac{P({\rm x}_n, {\rm z}_n| \theta)}{P(z_n | x_n, \theta^{(s)})} $$
$$  =\sum_{n=1}^N \sum_{z_n} P(z_n | x_n, \theta^{(s)}) \log P({\rm x}_n, {\rm z}_n| \theta) - \sum_{n=1}^N \sum_{z_n} P(z_n | x_n, \theta^{(s)}) \log P(z_n | x_n, \theta^{(s)}) $$

$$= Q(\theta | \theta^{(s)}) + H_{q_{s+1}}$$

where the second term, $H_{q_{s+1}}$, the entropy of $q_{s+1}$, does not depend on $\theta$. Therefore the maximum of this free energy wrt to $\theta$ is the same as the maximum of $Q$:

$$\theta_{s+1} = {\rm argmax}_\theta Q(\theta|\theta^{(s)})$$

completing the proof.

The algorithm is run until some form of convergence is reached (or a maximum number of iterations). Two different criteria are used typically to evaluate convergence:

* Convergence in the incomplete log-likelihood $l(\theta^{(s)})$, which we know from the previous proof that has to increase on each EM iteration. The only issue is that potentially might be computationally expensive to evaluate, since it requires the integration over the latent variables.

* Convergence in parameters, meaning that two subsequent set of parameters are close enough using some distance metric, for instance Euclidean distance:

$$\|\theta^{(s+1)} - \theta^{(s)}\|_2 \leq \text{threshold}$$

In the following examples we will see examples of a general rule when using EM, namely that the estimators of the parameters $\theta$ obtained in the M-step are the ones that we would get by optimizing the incomplete likelihood but with the values of the latent variables replaced by their expectations under $P(z_n | x_n, \theta^{(s)})$

##### Example 1: Gaussian Mixture Model

As a first example we derive EM for the Gaussian Mixture Model (GMM). The complete log-likelihood for this model reads:

$$\log \Pi_n P(\vec{x_n}, z_n|\theta) = \log \Pi_n \Pi_{k=1}^K \left(\pi_k {\mathcal N}(\vec{x_n}|\vec{\mu}_k, \Sigma_k)\right)^{\delta_{z_n,k}} =  \sum_n \sum_{k=1}^K  \delta_{z_n,k} \left( \log \pi_k + \log {\mathcal N}(\vec{x_n}|\vec{\mu}_k, \Sigma_k)\right) $$

The set of parameters $\theta$ of the model are the segment probabilities $\pi_k$ and Gaussian parameters $\vec{\mu}_k, \Sigma_k$. Given observations $\vec{x_n}$ and a current estimation of parameters $\theta^{(s)}$, where $s$ is the index for the current EM iteration, we infer the distribution of the latent variables (E-step):

$$\gamma_{n,k}^{(s)} \equiv P(z_n=k|\vec{x}_n, \theta^{(s)}) = \frac{\pi_k^s {\mathcal N}(\vec{x_n}|\vec{\mu}_k^s, \Sigma_k^s)}{\sum_{k'=1}^K \pi_{k'}^s {\mathcal N}(\vec{x_n}|\vec{\mu}_{k'}^s, \Sigma_{k'}^s)}$$

where we have used Bayes theorem. Now we write the expected log-likelihood with respect to this distribution, which again for simplicity of notation we denote as $\mathbb{E}_s[...]$:

$$Q(\theta | \theta^{(s)}) = \mathbb{E}_s\left[\log \Pi_n P(\vec{x_n}, z_n|\theta)\right] =  \sum_n \sum_{k=1}^K \mathbb{E}_s\left[\delta_{z_n,k}\right] \left( \log \pi_k + \log {\mathcal N}(\vec{x_n}|\vec{\mu}_k, \Sigma_k)\right)$$

$$=\sum_n \sum_{k=1}^K \gamma_{n,k}^{(s)} \left( \log \pi_k + \log {\mathcal N}(\vec{x_n}|\vec{\mu}_k, \Sigma_k)\right)$$

Now we apply the M-step, finding the estimators for the parameters that maximize the expected log-likelihood. For the case of $\pi_k$ we need to introduce the constraint $\sum_k \pi_k = 1$:

$$\max_{\pi_k} Q(\theta|\theta^{(s)}) + \lambda (\sum_{k'} \pi_{k'} -1) \rightarrow \pi_k^{s+1} = \frac{1}{N} \sum_{n=1}^N \gamma_{n,k}^{(s)}$$

Similarly we can find the estimators for the Gaussian parameters:

$$\vec{\mu}_k^{s+1} = \frac{1}{N \pi_k^{s+1}} \sum_{n=1}^N \gamma_{n,k}^{(s)} \vec{x_n}$$

$$\Sigma_k^{s+1} = \frac{1}{N \pi_k^{s+1}} \sum_{n=1}^N \gamma_{n,k}^{(s)} (\vec{x_n} - \vec{\mu}_k^{s+1})(\vec{x_n} - \vec{\mu}_k^{s+1})^t$$

From these estimators, we can easily verify that indeed they are of the form of the estimators we would obtain for the complete log-likelihood, but with the hidden variables replaced by their expectations under the posterior $P(z_n=k|\vec{x}_n, \theta^{(s)})$. Another interesting point to remark is how the EM algorithm for the GMM is essentially a "soft" version of K-means, where instead of having hard assignments to the cluster with the nearest centroid, we have soft assignments to each of the Gaussian distributions. We left to the student the task, as an exercise, to show how EM converges to K-means in the particular case of spherical distributions $\Sigma_k = \epsilon I$ in the limit $\epsilon \rightarrow 0$.

Let us now illustrate the algorithm in practice. We apply the *Good and Bad Data Model* (GBDM) to detect anomalies in the daily returns of BBVA stock. 

The intuition behind GBDM is that, under normal market conditions, price returns approximately follow a Gaussian distribution, consistent with the Geometric Brownian Motion (GBM) model for stock prices first proposed by Samuelson. Yet, it is well established that financial markets can experience episodes of extreme stress in which returns deviate sharply from the predictions of GBM (for example, during the COVID-19 confinement, the Brexit referendum, or the first election of Donald Trump). The GBDM captures these empirical features by combining two components: a Gaussian distribution representing the *good* regime of normal market behavior, and a second Gaussian distribution accounting for the *bad* regime of stressed conditions. In this way, the model provides a simple but powerful generative framework for distinguishing between typical fluctuations and anomalous events in financial time series.

Specifically, we consider a fixed 10-year window, compute daily returns, and fit the model to this time series using the Expectation–Maximization (EM) algorithm. For initialization, we set the mean of the historical returns as the common mean of both the good and bad data components. The standard deviation of the good data distribution is initialized with the historical standard deviation of returns, while the bad data distribution is initialized with twice this value. As a prior probability, we assume that 95% of observations belong to the good regime. Importantly, the final results are quite robust to these initialization choices, which suggests that the model reliably captures the distinction between normal and anomalous returns.

We check that the EM algorithm behaves as expected, i.e. the incomplete log-likelihood always increases with each iteration of the algorithm, and it reaches convergence. This is shown in the following figure:

```{figure} figures/GBDM_loglikelihood.png
:name: fig:GBDM_loglikelihood
:width: 8in
Log-likelihood of the GBDM calculated with the parameters obtained at each iteration. As expected from the theoretical formulation of the algorithm, the log-likelihood cannot decrease at any iteration of EM. 
```

To classify anomalies, we use a $P(\text{bad}|D) > 0.5$ rule to classify data as abnormal. In the following two figures we can see the results of the model in both the histogram and time-series of daily returns of BBVA. The GBDM partitions the data in two clusters: one that captures normal financial conditions, and a second one that flags periods of stress as well as exuberance (abnormally high negative and positive returns, respectively). By inspection of the data in the accompanying notebook we can see that the model correctly classifies the aforementioned events, since it flags the 2020-03-16 (the first lock-down day in Spain), the 2016-06-24 (the first trading day after the Brexit referendum) and the 2016-11-09 (the first trading day after Trump's election).


```{figure} figures/GBDM_returns_histogram.png
:name: fig:GBDM_returns_histogram
:width: 8in
Histogram of daily returns of BBVA's stock over 10 years from 2015 to 2025. The GBDM model has been used to flag anomalous returns, which are depicted in red. 
```

```{figure} figures/GBDM_returns_timeseries.png
:name: fig:GBDM_returns_timeseries
:width: 8in
Time-series of daily returns of BBVA's stock over 10 years. Again, red points depict days that have been classified as having abnormally high and low returns. 
```


##### Example 2: Hidden Markov Model (the Baum - Welch algorithm)

Let us turn now to Hidden Markov Models (HMMs). The complete log-likelihood looks:

$$\log\!\left[P(y_1) P(x_1|y_1) \prod_{t=2}^T P(y_t|y_{t-1}) P(x_t | y_t)\right] = \log P(y_1) + \log P(x_1|y_1) + \sum_{t=2}^T \left(\log P(y_t|y_{t-1}) + \log P(x_t | y_t)\right)$$

where $t$ is the index for the time series observations. The parameters of the model $\theta$ are the ones defining the transition and observation probabilities. These are time-independent since the distributions are stationary. Given an estimation of the parameters $\theta^{(s)}$ (we use $s$ for the EM iterations in this case), we can infer the latent variables of the model given the observations as:

$$P(y_{1}, ..., y_{T}| x_{1}, ..., x_{T}, \theta^{(s)})$$

Let us consider discrete variables and introduce some convenient notation:

$$a_{i,j} = P(y_{t} = Y_j|y_{t-1} = Y_i)$$

$$\pi_i = P(y_1 = Y_i)$$

$$b_{k,i} = P(x_t = X_k|y_t = Y_i)$$

Using indicator functions:

$$P(y_{1}) = \sum_i \pi_i^{\delta_{y_{1}, Y_i}}$$

$$P(y_{t}|y_{t-1}) = \sum_{i,j} a_{i,j}^{\delta_{y_{t}, Y_i} \delta_{y_{t-1}, Y_j}}$$

$$P(x_{t} | y_{t}) = \sum_{k,i} b_{k,i}^{\delta_{x_{t}, X_k}\delta_{y_{t}, Y_i}}$$

The complete log-likelihood can be then written as:

$$\sum_i \delta_{y_{1}, Y_i} \log \pi_i + \sum_{k,i} \delta_{x_{1}, X_k}\delta_{y_{1}, Y_i} \log b_{k,i} + \sum_{t=2} \left(\sum_{i,j} \delta_{y_{t}, Y_i} \delta_{y_{t-1}, Y_i} \log a_{i,j} + \sum_{k,i} \delta_{x_{t}, X_k}\delta_{y_{t}, Y_i} \log b_{k,i}\right)$$

We calculate the expected log-likelihood:

$$Q(\theta|\theta^{(s)}) = \sum_i \mathbb{E}_s[\delta_{y_{1}, Y_i}]\log \pi_i + \sum_{k,i} \delta_{x_{1}, X_k}\mathbb{E}_s[\delta_{y_{1}, Y_i}] \log b_{k,i} + \sum_{t=2} \left(\sum_{i,j} \mathbb{E}_s[\delta_{y_{t}, Y_i} \delta_{y_{t-1}, Y_j}] \log a_{i,j} + \sum_{k,i} \delta_{x_{t}, X_k} \mathbb{E}_s[\delta_{y_{t}, Y_i}]\log b_{k,i}\right)$$

where $E_s$ is the expectation with respect to the distribution of latent variables at iteration $s$, shown above. We define:

$$\gamma_{t}^{s,i} \equiv  E_s[\delta_{y_{t}, Y_i}] = P(y_{t} = Y_i| x_{1}, ..., x_{T},\theta^{(s)})$$

$$\chi_{t}^{s,i,j} \equiv E_s[\delta_{y_{t}, Y_i} \delta_{y_{t-1}, Y_j}] = P(y_{t}= Y_i, y_{t-1}= Y_j| x_{1}, ..., x_{T},\theta^{(s)})$$

Substituting it into the expected log-likelihood:

$$Q(\theta|\theta^{(s)}) = \sum_n \left(\sum_i \gamma_{1,n}^{s,i} \log \pi_i + \sum_{k,j} \delta_{x_{1,n}, X_k}\gamma_{t,n}^{s,i} \log b_{k,i} + \sum_{t=2} \left(\sum_{i,j} \chi_{t,n}^{s,i,j}  \log a_{i,j} + \sum_{k,i} \delta_{x_{t,n}, X_k}\gamma_{t,n}^{s,i}\log b_{k,i}\right)\right)$$

Now we can maximize the function with respect to parameters $\pi_i, a_{i,j}, b_{k,i}$ to find the estimators at iteration $s+1$:

$$\pi^{s+1}_i =  \gamma_{1}^{s,i} $$

$$a_{i,j}^{s+1} = \frac{\sum_{t=1}^{T-1}\chi_{t}^{s,i,j}}{\sum_{t=1}^{T-1}\gamma_{t}^{s,i}}$$

$$b_{i,k}^{s+1} = \frac{\sum_{t=1}^T \delta_{x_{t}, X_k} \gamma_{t}^{s,i}}{\sum_{t=1}^{T-1}\gamma_{t}^{s,i}}$$

It remains to show how to calculate at each iteration the expectations from the E-step. This can be done by introducing a set of two helper probabilities. The forward probability:

$$\alpha_{i}^s(t) \equiv P(x_{1} = X_{k_1}, ..., x_{t} = X_{k_t}, y_{t} = Y_i| \theta^{(s)})$$

which can be calculated recursively:

$$\alpha_{i}^s(1) = P(x_{1} = X_{k_1}, y_{1} = Y_i| \theta^{(s)})$$

$$= P(x_{1} = X_{k_1}| y_{1}=Y_i,  \theta^{(s)}) P (y_{1} = Y_i| \theta^{(s)}) = b_{k_1,i}^s \pi_i^s$$

and

$$\alpha_{i}^s(t+1) = P(x_{1} = X_{k_1}, ..., x_{t+1} = X_{k_{t+1}}, y_{t+1} = Y_i| \theta^{(s)}) $$

$$= \sum_{i'} P(x_{1} = X_{k_1}, ..., x_{t+1} = X_{k_{t+1}}, y_{t} = Y_{i'}, y_{t+1} = Y_i| \theta^{(s)})$$

$$ = \sum_{i'} P(x_{t+1} = X_{k_{t+1}}, y_{t+1} = Y_i| x_{1} = X_{k_1}, ..., x_{t} = X_{k_{t}}, y_{t} = Y_{i'}, \theta^{(s)}) P(x_{1} = X_{k_1}, ..., x_{t} = X_{k_{t}}, y_{t} = Y_{i'}| \theta^{(s)}) $$

$$= \sum_{i'} P(x_{t+1} = X_{k_{t+1}}, y_{t+1} = Y_i| y_{t} = Y_{i'}, \theta^{(s)}) \alpha_{i'}^s(t) $$

$$= \sum_{i'} P(x_{t+1} = X_{k_{t+1}}| y_{t+1} = Y_i, \theta^{(s)})P(y_{t+1} = Y_i | y_{t} = Y_{i'}, \theta^{(s)}) \alpha_{i'}^s(t) $$

$$= b_{k_{t+1},i}^s \sum_{i'} a_{i,i'}^s \alpha_{i',n}^s(t)$$

And the backward probability:

$$\beta_{i}^s(t) \equiv P(x_{t+1} = X_{k_{t+1}}, ..., x_{T} = X_{k_T}| y_{t} = Y_i, \theta^{(s)})$$

As an exercise, we let the student to derive the recursive formulae for its calculation:

$$\beta_{i}^s(T) = 1$$

$$\beta_{i}^s(t) = \sum_{i'} \beta_{i'}^s(t+1) a_{i',i}^s b_{k_{t+1},i'}^s$$

We can now write the probabilities of the latent variables as a function of these helper probabilities using Bayes' theorem:

$$\gamma_{t}^{s,i}  = P(y_{t} = Y_i| x_{1}, ..., x_{T},\theta^{(s)}) = \frac{P(y_{t} = Y_i, x_{1}, ..., x_{T}|\theta^{(s)})}{P(y_{t} = Y_i|\theta^{(s)})} $$

$$= \frac{P(x_{t+1}, ..., x_{T}|y_{t} = Y_i,x_{1}, ..., x_{t}, \theta^{(s)}) P(y_{t} = Y_i,x_{1}, ..., x_{t}| \theta^{(s)})}{\sum_{i'}P(y_{t} = Y_{i'}, x_{1}, ..., x_{T}|\theta^{(s)})} $$

$$= \frac{\alpha_{i}^s(t) \beta_{i}^s(t)}{\sum_{i'}\alpha_{i'}^s(t) \beta_{i'}^s(t)}$$

and

$$\chi_{t}^{s,i,j} = P(y_{t}= Y_i, y_{t-1}= Y_j| x_{1}, ..., x_{T},\theta^{(s)}) = \frac{P(y_{t}= Y_i, y_{t-1}= Y_j, x_{1}, ..., x_{T}|\theta^{(s)})}{P(x_{1}, ..., x_{T}|\theta^{(s)})} $$

$$= \frac{P(x_{t}, ..., x_{T}| y_{t}= Y_i,  y_{t-1}= Y_j, x_{1}, ..., x_{t-1},\theta^{(s)}) P(y_{t}= Y_i, y_{t-1}= Y_j, x_{1}, ..., x_{t-1}|\theta^{(s)}}{P(x_{1}, ..., x_{T}|\theta^{(s)})} $$

$$= \frac{P(x_{t}, ..., x_{T}| y_{t}= Y_i,\theta^{(s)}) P(y_{t}= Y_i| y_{t-1}= Y_j, x_{1}, ..., x_{t-1},\theta^{(s)})P(y_{t-1}= Y_j, x_{1}, ..., x_{t-1},\theta^{(s)})}{P(x_{1}, ..., x_{T}|\theta^{(s)}) } $$

$$=\frac{P(x_{t}|y_{t}= Y_i,\theta^{(s)}) P(x_{t+1}, ..., x_{T}, y_{t}= Y_i,\theta^{(s)}) a_{i,j}^s \alpha_{j}^s(t-1)}{P(x_{1}, ..., x_{T}|\theta^{(s)}) } $$

$$= \frac{b_{k_t, i}^s \beta_{i}^s(t) a_{i,j}^s \alpha_{j}^s(t-1)}{\sum_{i',j'} b_{k_t, i'}^s \beta_{i'}^s(t) a_{i',j'}^s \alpha_{j'}^s(t-1)}$$

This completes all the ingredients need to perform EM in the Baum-Welch algorithm. Given the set of parameters $\theta^{(s)}$ we use the forward and backward probabilities to update the estimations of the latent variables (E-step) which then are plugged in the estimators of $\theta^{(s+1)}$ (M-step) and we iterate until convergence. The only thing needed are initial estimates of the parameters, $\theta^{(0)}$, which could be random numbers or based on prior knowledge. A good choice of initialization can help to increase the speed of convergence.

###### Gaussian observation probabilities

So far we have considered only discrete transition and observation probabilities. We can consider different probability models within the HMM framework and Baum - Welch EM learning. If the observations are continuous variables, we can model their conditional distributions as Gaussian:

$$b_{i}(x_t) = P(x_t|y_t = Y_i) = {\mathcal N}(x|\mu_i, \sigma_i)$$

The extension to multi-variate Gaussian should be easy to derive. The expected log-likelihood now reads:

$$Q(\theta|\theta^{(s)}) = \left(\sum_i \gamma_{1}^{s,i} \log \pi_i -\frac{1}{2} \sum_{j} \gamma_{t}^{s,i} (\frac{(x_{1} - \mu_i)^2}{\sigma_i^2} + \log( 2\pi \sigma_i^2)) + \sum_{t=2} \left(\sum_{i,j} \chi_{t}^{s,i,j}  \log a_{i,j} -\frac{1}{2} \sum_{i} \gamma_{t}^{s,i}(\frac{(x_{t} - \mu_i)^2}{\sigma_i^2} + \log( 2\pi \sigma_i^2)) \right)\right)$$

We leave as an exercise to work the expressions for the EM estimators of the parameters of the Gaussian (the rest of estimators don't change):

$$\mu_i^{(s+1)} = \frac{ \sum_{t=1}^T \gamma_{t}^{s,i} x_{t}}{\sum_{t=1}^{T}\gamma_{t}^{s,i}}$$

$$(\sigma_i^{(s+1)})^2 = \frac{\sum_{t=1}^T \gamma_{t}^{s,i} (x_{t} - \mu_i^{(s+1)})^2}{\sum_{t=1}^{T}\gamma_{t}^{s,i}}$$

which are similar to the GMM ones --in fact HMM models can be interpreted as time-series Gaussian Mixture Models.

##### Example 3: Local Level Model (simple case of a Kalman Filter)

Recall that the local level model equations are given by:

$$y_{t+1} = y_t + w_t, w_t \sim {\mathcal N}(0, \sigma_w^2)$$

$$x_t = y_t + v_t, v_t \sim {\mathcal N}(0, \sigma_v^2)$$

Assume we have observations $x_{0:T}$. The complete log-likelihood is similar to the one for the HMM, only now we exploit the properties of the Gaussian distributions:

$$l= \sum_{t=1}^T \log P(x_t|y_t)P(y_t|y_{t-1}) = -\sum_{t=1}^T \left(\frac{1}{2} \log 2\pi \sigma_v^2 + \frac{(x_t-y_t)^2 }{2\sigma_v^2}+ \frac{1}{2} \log 2\pi \sigma_w^2 + \frac{(y_{t+1}-y_t)^2}{2\sigma_w^2} \right)$$

As usual with EM we derive the iterative equations using induction: we assume we have already a set of parameters estimated at iteration $s$, $\theta^{(s)} =\{\sigma_v^{(s)}, \sigma_w^{(s)}\}$ and derive the updates for iteration $s+1$. To initialize the algorithm we need a parameter seed that can be based on general heuristics or prior information. We start with the E-step, where we compute the expectation of the log-likelihood using the best inference available on the latent variables at the current iteration, $P(y_t|x_{0:T}, \theta^{(s)})$:


$$Q(\theta|\theta^{(s)}) = -\sum_{t=1}^T \left(\frac{1}{2} \log 2\pi \sigma_v^2 + \frac{\mathbb{E}_s[(x_t-y_t)^2] }{2\sigma_v^2}+ \frac{1}{2} \log 2\pi \sigma_w^2 + \frac{\mathbb{E}_s[(y_{t+1}-y_t)^2]}{2\sigma_w^2} \right)$$

where $\mathbb{E}_s[...] \equiv \mathbb{E}[... |x_{0:T}, \theta^{(s)}]$. Let us compute the first of the expectations:

$$\mathbb{E}_s[(x_t-y_t)^2] = \mathbb{E}_s[x_t^2 + y_t^2 - 2x_t y_t] = x_t^2 + \mathbb{E}_s[y_t^2] - 2 x_t \mathbb{E}_s[y_t] = x_t^2 + (\hat{y}_{t|T}^{(s)})^2 + (\sigma_{t|T}^{(s)})^2 - 2 x_t \hat{y}_{t|T}^{(s)} $$

where we have used the smoothing equations introduced previously, only their iterative computation is done using parameters $\theta^{(s)}$. The second one can be computed as: 

$$\mathbb{E}_s[(y_{t+1}-y_t)^2] = \mathbb{E}_s[y_{t+1}^2 + y_t^2 - 2y_{t+1} y_t] = \mathbb{E}_s[y_{t+1}^2] + \mathbb{E}_s[y_t^2] - 2 \mathbb{E}_s[y_{t+1} y_t] \\= (\hat{y}_{t+1|T}^{(s)})^2 + (\sigma_{t+1|T}^{(s)})^2  + (\hat{y}_{t|T}^{(s)})^2 + (\sigma_{t|T}^{(s)})^2 - 2 \sigma^{(s)}_{t+1,t|T}  -  2 \hat{y}_{t+1|T}^{(s)} \hat{y}_{t|T}^{(s)} \\ = (\hat{y}_{t+1|T}^{(s)} - \hat{y}_{t|T}^{(s)})^2 +  (\sigma_{t+1|T}^{(s)})^2 + (\sigma_{t|T}^{(s)})^2 - 2 \sigma^{(s)}_{t+1,t|T} $$

where we have introduced the smoothed estimation of the one-lag covariance $\sigma_{t+1,t|T}^{(s)} \equiv \mathbb{E}_s[y_{t+1} y_t] - \hat{y}_{t+1|T}^{(s)} \hat{y}_{t|T}^{(s)}$. A derivation of the recursive equation to compute this covariance can be checked in {cite:p}`murphy2013machine`: 

$$\sigma_{t+1,t|T}^{(s)} =  J_t (\sigma_{t+1|T}^{(s)})^2 $$

where we have introduced the smoother gain $J_t$:

$$J_t \equiv \frac{ (\sigma_{t|t}^{(s)})^2}{ (\sigma_{t+1|t}^{(s)})^2}$$

Let us move now into the M-step, where we obtain new estimators for the parameters of the model by maximizing the expected complete likelihood. We compute the extremes and leave the interested reader the evaluation of the second derivatives to verify that they are indeed maxima: 

$$\frac{\partial}{\partial \sigma_v^2} Q(\theta|\theta^{(s)}) = \sum_{t=1}^T \left(\frac{1}{2\sigma_v^2} -\frac{\mathbb{E}_s[(x_t-y_t)^2] }{2\sigma_v^4}\right) =0 \rightarrow (\sigma_v^{(s+1)})^2 =  \frac{1}{T}\sum_{t=1}^T \mathbb{E}_s[(x_t-y_t)^2] $$

$$\frac{\partial}{\partial \sigma_w^2} Q(\theta|\theta^{(s)}) = \sum_{t=1}^{T-1} \left(\frac{1}{2\sigma_w^2} -\frac{\mathbb{E}_s[(y_{t+1}-y_t)^2] }{2\sigma_w^4}\right) =0 \rightarrow (\sigma_w^{(s+1)})^2 = \frac{1}{T-1} \sum_{t=1}^{T-1} \mathbb{E}_s[(y_{t+1}-y_t)^2] $$

The new estimators depend on the expectations calculated in the E-step, which themselves are calculated doing a forward and smoothing passes over the data. 

This completes the derivation of the EM algorithm for the local level model, since now starting from a seed for the parameters, we can iteratively refine our estimators until we reach a convergence in terms of parameters or log-likelihood. 

To see the algorithm in action we simulate a local level model over 200 time-steps, with $\sigma_v^2 = 1.0$ and $\sigma_w^2 = 0.05$. Then we use the simulated data to find the parameters using Expectation Maximization. The algorithm reach quickly convergence, as seen in the figure below. As a sanity check of the implementation, we see that the log-likelihood over EM iterations never decreases. 

```{figure} figures/local_level_em_convergence.png
:name: fig:local_level_em_convergence
:width: 8in
Log-likelihood of the local level model evaluated with the estimation of the parameters using EM for each iteration. We see that log-likelihood never decreases, which is a sanity check for the correctness of the implementation.
```

The converged parameters for this simulation are $\hat{\sigma}_v^2 = 0.872$ and $\hat{\sigma}_w^2 = 0.054$, which are reasonable approximations although not exact, since EM does not guarantee to reach the maximum of the likelihood. Finally, we run the smoother using the converged parameters and compare it with the observations and the true latent state variable. The smoother provides a good approximation for the true latent state, which remains within a two sigma band for the full simulation. 


```{figure} figures/local_level_em_smoothing.png
:name: fig:local_level_em_smoothing
:width: 8in
Simulated latent state variable and observations for the local level model with $\sigma_v^2 = 1.0$ and $\sigma_w^2 = 0.05$. The green line shows the inferred latent state using the smoothing algorithm, with a two sigma confidence interval shaded.
```

## Exercises

1. **Beta-binomial conjugate update.** A coin is tossed $n = 20$ times yielding $k = 14$ heads. Starting from a uniform prior $\text{Beta}(1,1)$: (a) Write down the posterior distribution and identify its parameters. (b) Compute the posterior mean and compare it to the MLE estimate. (c) Compute the 95% credible interval. (d) How many additional fair-coin tosses would be needed, on average, for the posterior mean to fall within 0.01 of 0.5?

2. **BLR predictive distribution.** In the Bayesian linear regression model with prior $p(\mathbf{w}) = \mathcal{N}(\mathbf{0}, \alpha^{-1}\mathbf{I})$ and noise precision $\beta$, the predictive distribution at a new point $x_*$ is $p(y_* \mid x_*, \mathcal{D}) = \mathcal{N}(\mu_*, \sigma_*^2)$. (a) Derive $\mu_* = \mathbf{m}_N^T \boldsymbol{\phi}(x_*)$ and $\sigma_*^2 = \beta^{-1} + \boldsymbol{\phi}(x_*)^T \mathbf{S}_N \boldsymbol{\phi}(x_*)$ from the posterior $p(\mathbf{w} \mid \mathcal{D}) = \mathcal{N}(\mathbf{m}_N, \mathbf{S}_N)$. (b) With $\alpha = 1$, $\beta = 10$, feature map $\boldsymbol{\phi}(x) = (1, x)^T$, and training data $\{(0.2, 1.1), (0.5, 2.3), (0.8, 2.9)\}$, compute $\mathbf{m}_N$, $\mathbf{S}_N$, and the predictive distribution at $x_* = 0.5$.

3. **d-separation.** Consider a Bayesian network with nodes $\{A, B, C, D\}$ and edges $A \to B$, $A \to C$, $B \to D$, $C \to D$ (a "diamond" or "collider" structure). (a) List all the paths between $B$ and $C$. (b) Is $B$ d-separated from $C$ given $\emptyset$? Is it given $\{A\}$? Is it given $\{D\}$? (c) What does this imply about the conditional independence structure, and why does conditioning on the collider $D$ *open* the path between $B$ and $C$?

4. **EM convergence to k-means.** Show that in a Gaussian mixture model with equal spherical covariances $\boldsymbol{\Sigma}_k = \epsilon \mathbf{I}$ and equal mixing weights, as $\epsilon \to 0$: (a) The soft assignment $\gamma_{n,k} = P(z_n = k \mid \mathbf{x}_n, \theta) \to \mathbf{1}[k = k^*(n)]$ where $k^*(n) = \arg\min_k \|\mathbf{x}_n - \boldsymbol{\mu}_k\|^2$. (b) The M-step centroid update $\boldsymbol{\mu}_k^{(s+1)} = \sum_n \gamma_{n,k} \mathbf{x}_n / \sum_n \gamma_{n,k}$ reduces to the k-means update. (c) Why does EM with spherical GMMs not converge to a global minimum in general?
